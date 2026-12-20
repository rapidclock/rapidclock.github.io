---
title: GORM
description: Working with a SQL database from Go using GORM. Models and migrations, creating and querying rows, transactions that roll back, avoiding N+1 queries with Preload, and the zero-value traps.
permalink: /languages/frameworks/go/gorm/
level: Intermediate
time: 25 min
prereqs:
  - /languages/frameworks/go/gin/
next:
  - /languages/frameworks/go/echo/
requires:
  go: [gorm.io/gorm, github.com/glebarez/sqlite]
---

## What it's for

Almost every backend stores its data in a SQL database. Go's standard `database/sql` package gives you connections and lets you run SQL, but you write every query by hand and copy each column into a struct field yourself. GORM is an ORM (object-relational mapper): you describe tables as Go structs, and it writes the `INSERT`, `SELECT` and `UPDATE` statements and fills your structs with the results. It also creates tables from your structs, wraps work in transactions, and loads related rows (a user's orders, say) for you.

It's the most popular ORM in Go and supports PostgreSQL, MySQL, SQLite and SQL Server through drivers. The examples on this page use SQLite in memory, so they run anywhere with no database server.

## The mental model

**A struct is a table, a field is a column.** `type User struct { ID uint; Email string }` maps to a `users` table with `id` and `email` columns. GORM picks the names (plural, snake_case) and treats a field called `ID` as the primary key. Struct tags add details: `gorm:"uniqueIndex;not null"`.

**`*gorm.DB` is a query you build up.** `db.Where("credits >= ?", 50).Order("name").Find(&users)` chains conditions and runs when it reaches a finishing method such as `Find`, `First`, `Create`, `Update` or `Delete`. The `?` placeholders become bound parameters, so values are never pasted into the SQL text.

**Errors live on the result.** Each finishing method returns a `*gorm.DB`; check its `.Error`. `res.RowsAffected` tells you how many rows a write touched. Forgetting to check `.Error` is the easiest way to lose a failure silently.

**Relations are fields too.** `Orders []Order` on `User` plus a `UserID` field on `Order` is a has-many relation. GORM doesn't load it unless you ask with `Preload("Orders")`.

**A transaction is a function.** `db.Transaction(func(tx *gorm.DB) error { ... })` commits if the function returns `nil` and rolls everything back if it returns an error. Inside it, use `tx`, never the outer `db`.

## A complete example

A small shop: users with credits, and orders that spend them. The program creates tables, inserts rows, shows the two "not found" behaviours, runs a checkout that commits and one that rolls back, compares loading orders in a loop with `Preload`, and ends with the zero-value trap in `Updates`. It counts `SELECT` statements with a callback so you can see what each style costs.

```go
package main

import (
	"errors"
	"fmt"
	"log"

	"github.com/glebarez/sqlite"
	"gorm.io/gorm"
	"gorm.io/gorm/logger"
)

// Each struct is a table. ID is the primary key; Orders is a has-many
// relation found through the UserID column on orders.
type User struct {
	ID      uint
	Email   string `gorm:"uniqueIndex;not null"`
	Name    string `gorm:"not null"`
	Credits int    `gorm:"not null;default:0"`
	Orders  []Order
}

type Order struct {
	ID     uint
	UserID uint `gorm:"index;not null"`
	Item   string
	Price  int
}

var ErrNotEnoughCredits = errors.New("not enough credits")

type Item struct {
	Name  string
	Price int
}

// checkout charges the user for every item and records an order for
// each, all in one transaction: either the whole cart goes through,
// or nothing is saved.
func checkout(db *gorm.DB, userID uint, cart []Item) error {
	return db.Transaction(func(tx *gorm.DB) error {
		for _, it := range cart {
			// Check and subtract in one statement, so two checkouts
			// running at once can't both spend the same credits.
			res := tx.Model(&User{}).
				Where("id = ? AND credits >= ?", userID, it.Price).
				Update("credits", gorm.Expr("credits - ?", it.Price))
			if res.Error != nil {
				return res.Error
			}
			if res.RowsAffected == 0 {
				return fmt.Errorf("%s: %w", it.Name, ErrNotEnoughCredits)
			}
			order := Order{UserID: userID, Item: it.Name, Price: it.Price}
			if err := tx.Create(&order).Error; err != nil {
				return err
			}
		}
		return nil // commit
	})
}

func main() {
	// Silent logger keeps the output readable; TranslateError turns
	// driver-specific errors into gorm.ErrDuplicatedKey and friends.
	db, err := gorm.Open(sqlite.Open(":memory:"), &gorm.Config{
		Logger:         logger.Default.LogMode(logger.Silent),
		TranslateError: true,
	})
	if err != nil {
		log.Fatal(err)
	}
	// An in-memory SQLite database lives in one connection.
	sqlDB, _ := db.DB()
	sqlDB.SetMaxOpenConns(1)

	// Count SELECT statements so we can see what each style costs.
	queries := 0
	db.Callback().Query().After("gorm:query").Register("count", func(*gorm.DB) {
		queries++
	})

	if err := db.AutoMigrate(&User{}, &Order{}); err != nil {
		log.Fatal(err)
	}

	// Create fills in the generated ID.
	users := []User{
		{Email: "ada@example.com", Name: "Ada", Credits: 100},
		{Email: "grace@example.com", Name: "Grace", Credits: 30},
		{Email: "linus@example.com", Name: "Linus", Credits: 60},
	}
	if err := db.Create(&users).Error; err != nil {
		log.Fatal(err)
	}
	fmt.Println("created ids", users[0].ID, users[1].ID, users[2].ID)

	err = db.Create(&User{Email: "ada@example.com", Name: "Ada again"}).Error
	fmt.Println("duplicate email:", errors.Is(err, gorm.ErrDuplicatedKey))

	// First returns ErrRecordNotFound; Find into a slice does not.
	var missing User
	err = db.First(&missing, 999).Error
	fmt.Println("first 999:", errors.Is(err, gorm.ErrRecordNotFound))
	var none []User
	err = db.Where("credits > ?", 1000).Find(&none).Error
	fmt.Println("find rich:", len(none), "rows, err =", err)

	// Conditions, ordering and limits chain into one query.
	var top []User
	db.Where("credits >= ?", 50).Order("credits desc").Find(&top)
	for _, u := range top {
		fmt.Printf("  %s has %d\n", u.Name, u.Credits)
	}

	// One cart that succeeds, and one that fails halfway and rolls back.
	err = checkout(db, users[0].ID, []Item{
		{"book", 40}, {"lamp", 25},
	})
	fmt.Println("ada's cart:", err)
	err = checkout(db, users[1].ID, []Item{
		{"desk", 20}, {"chair", 15},
	})
	fmt.Println("grace's cart:", err)
	err = checkout(db, users[2].ID, []Item{
		{"pen", 5},
	})
	fmt.Println("linus's cart:", err)

	var grace User
	db.First(&grace, users[1].ID)
	var graceOrders int64
	db.Model(&Order{}).Where("user_id = ?", grace.ID).Count(&graceOrders)
	fmt.Println("grace still has", grace.Credits, "credits and", graceOrders, "orders")

	// Loading orders one user at a time: 1 + N queries.
	queries = 0
	var all []User
	db.Order("id").Find(&all)
	for i := range all {
		db.Where("user_id = ?", all[i].ID).Find(&all[i].Orders)
	}
	fmt.Println("loop:", queries, "queries")

	// Preload fetches every user's orders in one extra query.
	queries = 0
	var loaded []User
	db.Preload("Orders").Order("id").Find(&loaded)
	fmt.Println("preload:", queries, "queries")
	for _, u := range loaded {
		fmt.Printf("  %s: %d credits, %d orders\n", u.Name, u.Credits, len(u.Orders))
	}

	// Updates with a struct skips zero values, so this changes nothing.
	db.Model(&User{ID: users[2].ID}).Updates(User{Credits: 0})
	var linus User
	db.First(&linus, users[2].ID)
	fmt.Println("after struct update:", linus.Credits)

	// A map (or Select) writes zero values too.
	db.Model(&User{ID: users[2].ID}).Updates(map[string]any{"credits": 0})
	db.First(&linus, users[2].ID)
	fmt.Println("after map update:", linus.Credits)
}

// Output:
// created ids 1 2 3
// duplicate email: true
// first 999: true
// find rich: 0 rows, err = <nil>
//   Ada has 100
//   Linus has 60
// ada's cart: <nil>
// grace's cart: chair: not enough credits
// linus's cart: <nil>
// grace still has 30 credits and 0 orders
// loop: 4 queries
// preload: 2 queries
//   Ada: 35 credits, 2 orders
//   Grace: 30 credits, 0 orders
//   Linus: 55 credits, 1 orders
// after struct update: 55
// after map update: 0
```

Look at Grace's cart. The desk cost 20 and she had 30, so the first `UPDATE` and `INSERT` succeeded. The chair then failed, `checkout` returned an error, and the transaction undid the desk as well: she still has 30 credits and no orders. Without the transaction she'd have been charged for half a cart.

The loop and `Preload` load exactly the same data. The loop runs one query for users and one per user for their orders (1 + 3 = 4); `Preload` runs one for users and one `WHERE user_id IN (1, 2, 3)` for all their orders. With 3 users the difference is small. With 3,000 it's 3,001 queries against 2.

## Mistakes that bite

- **Not checking `.Error`.** `db.Create(&u)` compiles fine on its own and drops any error. Always use `if err := db.Create(&u).Error; err != nil`.
- **`Updates` with a struct skips zero values.** `Updates(User{Credits: 0})` writes nothing, because GORM can't tell "set to 0" from "not set". Use a map, `Update("credits", 0)`, or `Select("Credits").Updates(...)`.
- **`default:` tags swallow zero values on insert, too.** With ``Active bool `gorm:"default:true"` ``, creating a user with `Active: false` stores `true`. Use a pointer (`*bool`) or drop the default when false is a meaningful value.
- **`First` vs `Find`.** `First` returns `gorm.ErrRecordNotFound` when there's no row; `Find` returns no error and an empty result. Handle each the way it reports.
- **N+1 queries.** Loading relations inside a loop sends one query per row. Use `Preload` (or a `Joins`) and watch the query count in your logs.
- **Read, check, then write.** Reading credits, comparing in Go and writing the new value lets two concurrent requests both spend the same credits. Do the check in the `UPDATE` itself (`WHERE credits >= ?` with `gorm.Expr("credits - ?", price)`) and look at `RowsAffected`, or lock the row with `clause.Locking{Strength: "UPDATE"}`.
- **Using `db` inside a transaction.** Queries on the outer `db` run on a different connection, outside the transaction, and won't roll back. Use the `tx` you were given.
- **`AutoMigrate` as your migration tool.** It adds missing tables, columns and indexes, but it never drops or renames anything and can't move data. For production schemas, use versioned migrations (goose, golang-migrate, Atlas).
- **Building SQL with `fmt.Sprintf`.** `db.Where(fmt.Sprintf("name = '%s'", name))` is SQL injection. Always pass values as `?` arguments.

## When to use it

GORM fits CRUD-heavy services where most queries are "load this record and its relations, change a few fields, save it": admin back-ends, internal tools, typical REST APIs. You write less code, migrations are quick to start with, and switching between SQLite in tests and PostgreSQL in production is a one-line change.

It's a weaker fit when queries are the heart of the system: reporting with complex joins and window functions, tight performance budgets, or teams that want to review the exact SQL that runs. There GORM's reflection and hidden queries get in the way, and writing SQL directly is clearer.

## Alternatives

| Option | Choose it when |
| --- | --- |
| `database/sql` | You want no dependency and full control, and don't mind scanning rows yourself |
| sqlc | You write SQL in `.sql` files and want type-safe Go functions generated from it |
| sqlx | `database/sql` plus scanning rows straight into structs; you still write the SQL |
| pgx | PostgreSQL only, with the fastest driver and Postgres features like `COPY` and listen/notify |
| ent | A schema-as-code ORM with generated, type-checked query builders and graph traversals |
| Bun | A lighter ORM that stays close to SQL, with good PostgreSQL support |

## Check yourself

<details class="check">
<summary>Grace's cart fails on the second item. Why is the first item not saved?</summary>
<p>Both items were written inside db.Transaction. checkout returned an error, so GORM rolled back the transaction, undoing the first UPDATE and INSERT as well.</p>
</details>

<details class="check">
<summary>db.Model(&amp;u).Updates(User{Name: "Ada", Credits: 0}) runs. Which columns change?</summary>
<p>Only name. Struct Updates skips fields holding their zero value, so Credits: 0 is ignored. Use a map or Select to write zero values.</p>
</details>

<details class="check">
<summary>A page lists 50 users and shows each user's order count, loading orders inside the loop. How many queries is that, and how do you fix it?</summary>
<p>51: one for the users and one per user. Preload("Orders") makes it 2, and for counts alone a single GROUP BY query is better still.</p>
</details>
