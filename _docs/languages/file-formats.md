---
title: "File Formats: CSV, JSON, TOML and YAML"
description: Reading and writing the four everyday data formats in Python, Rust and Go. What each format can and can't represent, how to turn text into typed, validated values, and the quirks that corrupt data quietly.
permalink: /languages/file-formats/
level: Intermediate
time: 30 min
prereqs:
  - /languages/file-io/
  - /languages/dictionaries/
next:
  - /languages/http-client/
  - /languages/frameworks/rust/serde-serde-json/
requires:
  python: [yaml]
  rust: [serde+derive, serde_json, csv, toml, yaml_serde]
  go: [github.com/pelletier/go-toml/v2, go.yaml.in/yaml/v3]
---

## Why it matters

Almost every program reads data someone else wrote: a spreadsheet export, an API response saved to disk, a config file, a Kubernetes manifest. The parsing library is rarely the problem. The problems are assumptions: that a column is always a number, that a field is always present, that `"0123"` stays a string, that `no` means the word "no".

This page treats each format the same way: what values it can represent, how to turn its text into typed values your program can trust, how to write it back out predictably, and the specific quirks that bite.

## The mental model

### Step 1: Serialization is a translation, and something is always lost

Your program has typed values: integers, dates, structs, lists. A file has text. **Serializing** turns values into text; **parsing** (deserializing) turns text back into values. Each format can only represent certain kinds of value, so anything outside that set has to be encoded by convention, and both sides have to agree on the convention.

| Format | Can represent | Can't represent directly |
| --- | --- | --- |
| CSV | A table of strings | Types, nesting, missing vs empty |
| JSON | Objects, arrays, strings, numbers, `true`/`false`, `null` | Dates, integers vs floats, comments |
| TOML | Tables, arrays, strings, integers, floats, booleans, dates | `null`, mixed-type data well |
| YAML | Everything JSON can, plus comments, anchors, multiple documents | Nothing obvious, which is part of the problem |

### Step 2: Parse into types, then validate

Parsing into a generic structure (a Python `dict`, Rust's `serde_json::Value`, Go's `map[string]any`) postpones every question: is `age` there? Is it a number? You end up checking at each use. Instead, decode into a **typed structure** that says what you expect: a dataclass, a struct with `#[derive(Deserialize)]`, a Go struct with field tags. The decoder then checks types for you in one place, at the edge of your program, and everything after it can trust the data. Add range and consistency checks right there too.

### Step 3: Numbers and text are not as simple as they look

- CSV has no types at all. `"007"`, `"1e5"` and `"TRUE"` are all just strings until you decide otherwise. Spreadsheets decide for you, which is how gene names like `SEPT2` became dates.
- JSON has one number type. JavaScript reads every number as a 64-bit float, so integers above 2⁵³ lose precision. IDs that big should be strings.
- YAML guesses types from how values look. In YAML 1.1 (which PyYAML implements), `no`, `off` and `yes` are booleans, `1:30` can be a number, and `0777` is octal.

### Step 4: Some formats stream, some don't

CSV and **NDJSON** (newline-delimited JSON: one JSON value per line) can be read one record at a time, so their size doesn't matter. A single JSON document, TOML file or YAML file is parsed as a whole. For big data, choose a streamable format or a streaming parser.

### Step 5: Write deterministically

When files are committed to Git or compared between runs, the same data should produce the same bytes: fixed key order, fixed indentation, a trailing newline. Python's `json.dumps(sort_keys=True)`, Go's `encoding/json` (which sorts map keys) and Rust structs (which keep field order) all make this easy.

## CSV: tables of strings

Read a CSV with a header, convert each row into a typed record, collect the rows that fail instead of crashing on the first one, then write a CSV that quotes values containing commas.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import csv
import io
from dataclasses import dataclass

DATA = """name,age,city
Ada,36,London
Grace,abc,New York
"Lovelace, Ada",36,"London, UK"
"""


@dataclass
class Person:
    name: str
    age: int
    city: str


if __name__ == "__main__":
    people, problems = [], []
    # For a real file: open(path, newline="", encoding="utf-8")
    for line_no, row in enumerate(csv.DictReader(io.StringIO(DATA)), start=2):
        try:
            people.append(Person(row["name"], int(row["age"]), row["city"]))
        except ValueError as err:
            problems.append(f"line {line_no}: {err}")

    print([p.name for p in people])   # ['Ada', 'Lovelace, Ada']
    print(problems)                   # ["line 3: invalid literal for int() with base 10: 'abc'"]

    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["name", "city"])
    writer.writerows((p.name, p.city) for p in people)
    print(out.getvalue(), end="")
    # name,city
    # Ada,London
    # "Lovelace, Ada","London, UK"
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use serde::{Deserialize, Serialize};

const DATA: &str = "name,age,city
Ada,36,London
Grace,abc,New York
\"Lovelace, Ada\",36,\"London, UK\"
";

#[derive(Debug, Deserialize)]
struct Person {
    name: String,
    age: u32,
    city: String,
}

#[derive(Serialize)]
struct Row<'a> {
    name: &'a str,
    city: &'a str,
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let mut reader = csv::Reader::from_reader(DATA.as_bytes()); // or Reader::from_path
    let mut people = Vec::new();
    let mut problems = Vec::new();
    for result in reader.deserialize::<Person>() {
        match result {
            Ok(p) => people.push(p),
            Err(e) => problems.push(e.to_string()),
        }
    }
    println!("{:?}", people.iter().map(|p| &p.name).collect::<Vec<_>>()); // ["Ada", "Lovelace, Ada"]
    println!("{:?}", problems);

    let mut writer = csv::Writer::from_writer(vec![]);
    for p in &people {
        writer.serialize(Row { name: &p.name, city: &p.city })?; // header comes from the struct
    }
    print!("{}", String::from_utf8(writer.into_inner()?)?);
    Ok(())
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"encoding/csv"
	"fmt"
	"os"
	"strconv"
	"strings"
)

const data = `name,age,city
Ada,36,London
Grace,abc,New York
"Lovelace, Ada",36,"London, UK"
`

type person struct {
	name string
	age  int
	city string
}

func main() {
	rows, err := csv.NewReader(strings.NewReader(data)).ReadAll() // or stream with Read()
	if err != nil {
		panic(err)
	}
	var people []person
	var problems []string
	for i, row := range rows[1:] { // skip the header
		age, err := strconv.Atoi(row[1])
		if err != nil {
			problems = append(problems, fmt.Sprintf("line %d: %v", i+2, err))
			continue
		}
		people = append(people, person{row[0], age, row[2]})
	}
	fmt.Println(len(people), people[1].name) // 2 Lovelace, Ada
	fmt.Println(problems)                    // [line 3: strconv.Atoi: parsing "abc": invalid syntax]

	w := csv.NewWriter(os.Stdout)
	w.Write([]string{"name", "city"})
	for _, p := range people {
		w.Write([]string{p.name, p.city}) // quotes fields containing commas
	}
	w.Flush()
	if err := w.Error(); err != nil {
		panic(err)
	}
}
```

</div>
</div>

## JSON: typed decoding

Decode into a struct, give optional fields a default, decide what to do with fields you don't expect, and write stable, pretty output.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import json
from dataclasses import dataclass, field, asdict

RAW = '{"id": 7, "name": "Ada", "tags": ["admin"], "extra": true}'


@dataclass
class User:
    id: int
    name: str
    tags: list[str] = field(default_factory=list)
    active: bool = True


def parse_user(text: str) -> User:
    data = json.loads(text)
    if not isinstance(data.get("id"), int) or not isinstance(data.get("name"), str):
        raise ValueError("id must be an integer and name a string")
    known = {k: v for k, v in data.items() if k in User.__dataclass_fields__}
    return User(**known)                 # unknown keys ("extra") are dropped


if __name__ == "__main__":
    user = parse_user(RAW)
    print(user)              # User(id=7, name='Ada', tags=['admin'], active=True)
    try:
        parse_user('{"id": "7", "name": "Ada"}')
    except ValueError as err:
        print("rejected:", err)
    print(json.dumps(asdict(user), sort_keys=True, indent=2))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use serde::{Deserialize, Serialize};

const RAW: &str = r#"{"id": 7, "name": "Ada", "tags": ["admin"], "extra": true}"#;

#[derive(Debug, Serialize, Deserialize)]
struct User {
    id: u64,
    name: String,
    #[serde(default)] // missing -> empty Vec
    tags: Vec<String>,
    #[serde(default = "yes")]
    active: bool,
}

fn yes() -> bool {
    true
}

fn main() {
    // Unknown fields are ignored by default; add #[serde(deny_unknown_fields)] to reject them.
    let user: User = serde_json::from_str(RAW).unwrap();
    println!("{:?}", user); // User { id: 7, name: "Ada", tags: ["admin"], active: true }

    match serde_json::from_str::<User>(r#"{"id": "7", "name": "Ada"}"#) {
        Ok(_) => println!("accepted"),
        Err(e) => println!("rejected: {e}"),
    }
    println!("{}", serde_json::to_string_pretty(&user).unwrap()); // fields in struct order
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bytes"
	"encoding/json"
	"fmt"
)

const raw = `{"id": 7, "name": "Ada", "tags": ["admin"], "extra": true}`

type User struct {
	ID     int64    `json:"id"`
	Name   string   `json:"name"`
	Tags   []string `json:"tags,omitempty"`
	Active bool     `json:"active"`
}

func parseUser(data []byte, strict bool) (User, error) {
	u := User{Active: true} // defaults: fields missing from the JSON keep these
	dec := json.NewDecoder(bytes.NewReader(data))
	if strict {
		dec.DisallowUnknownFields()
	}
	err := dec.Decode(&u)
	return u, err
}

func main() {
	u, err := parseUser([]byte(raw), false)
	fmt.Printf("%+v %v\n", u, err) // {ID:7 Name:Ada Tags:[admin] Active:true} <nil>

	_, err = parseUser([]byte(raw), true)
	fmt.Println("strict:", err) // strict: json: unknown field "extra"

	_, err = parseUser([]byte(`{"id": "7", "name": "Ada"}`), false)
	fmt.Println("rejected:", err)

	out, _ := json.MarshalIndent(u, "", "  ")
	fmt.Println(string(out))
}
```

</div>
</div>

## NDJSON: one record per line

Logs and data exports often use one JSON object per line. Each line is parsed on its own, so the file can be any size and a bad line doesn't spoil the rest.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import io
import json

LINES = """{"level": "info", "ms": 12}
{"level": "error", "ms": 340}
not json
{"level": "error", "ms": 95}
"""

if __name__ == "__main__":
    errors, total_ms, bad = 0, 0, []
    for n, line in enumerate(io.StringIO(LINES), start=1):   # a real file works the same
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            bad.append(n)
            continue
        if event.get("level") == "error":
            errors += 1
            total_ms += event.get("ms", 0)
    print(errors, total_ms, bad)        # 2 435 [3]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use serde::Deserialize;
use std::io::BufRead;

const LINES: &str = r#"{"level": "info", "ms": 12}
{"level": "error", "ms": 340}
not json
{"level": "error", "ms": 95}
"#;

#[derive(Deserialize)]
struct Event {
    level: String,
    #[serde(default)]
    ms: u64,
}

fn main() {
    let (mut errors, mut total_ms, mut bad) = (0, 0, vec![]);
    for (i, line) in LINES.as_bytes().lines().enumerate() {
        let line = line.unwrap();
        if line.trim().is_empty() {
            continue;
        }
        match serde_json::from_str::<Event>(&line) {
            Ok(e) if e.level == "error" => {
                errors += 1;
                total_ms += e.ms;
            }
            Ok(_) => {}
            Err(_) => bad.push(i + 1),
        }
    }
    println!("{errors} {total_ms} {:?}", bad); // 2 435 [3]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bufio"
	"encoding/json"
	"fmt"
	"strings"
)

const lines = `{"level": "info", "ms": 12}
{"level": "error", "ms": 340}
not json
{"level": "error", "ms": 95}
`

type event struct {
	Level string `json:"level"`
	MS    int    `json:"ms"`
}

func main() {
	sc := bufio.NewScanner(strings.NewReader(lines)) // os.File works the same
	errors, totalMS, n := 0, 0, 0
	var bad []int
	for sc.Scan() {
		n++
		if strings.TrimSpace(sc.Text()) == "" {
			continue
		}
		var e event
		if err := json.Unmarshal(sc.Bytes(), &e); err != nil {
			bad = append(bad, n)
			continue
		}
		if e.Level == "error" {
			errors++
			totalMS += e.MS
		}
	}
	fmt.Println(errors, totalMS, bad) // 2 435 [3]
}
```

</div>
</div>

## TOML: configuration

TOML was designed for config files: comments, real integers and dates, and sections that map cleanly onto nested structs. Python can read it with the standard library since 3.11.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import tomllib                      # read-only; use tomli-w to write
from dataclasses import dataclass

CONFIG = """
# Service settings
name = "billing"
port = 8080
started = 2026-01-15

[database]
url = "postgres://localhost/billing"
pool_size = 10
"""


@dataclass
class Database:
    url: str
    pool_size: int = 5


if __name__ == "__main__":
    data = tomllib.loads(CONFIG)    # for a file: tomllib.load(open(p, "rb"))
    db = Database(**data["database"])
    print(data["name"], data["port"], type(data["started"]).__name__)   # billing 8080 date
    print(db)   # Database(url='postgres://localhost/billing', pool_size=10)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use serde::Deserialize;

const CONFIG: &str = r#"
# Service settings
name = "billing"
port = 8080
started = 2026-01-15

[database]
url = "postgres://localhost/billing"
pool_size = 10
"#;

#[derive(Debug, Deserialize)]
struct Config {
    name: String,
    port: u16, // a port of 70000 would be rejected here
    started: toml::value::Datetime,
    database: Database,
}

#[derive(Debug, Deserialize)]
struct Database {
    url: String,
    #[serde(default = "five")]
    pool_size: u32,
}

fn five() -> u32 {
    5
}

fn main() {
    let cfg: Config = toml::from_str(CONFIG).unwrap();
    println!("{} {} {}", cfg.name, cfg.port, cfg.started); // billing 8080 2026-01-15
    println!("{:?}", cfg.database); // Database { url: "postgres://localhost/billing", pool_size: 10 }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"

	"github.com/pelletier/go-toml/v2"
)

const config = `
# Service settings
name = "billing"
port = 8080
started = 2026-01-15

[database]
url = "postgres://localhost/billing"
pool_size = 10
`

type Config struct {
	Name     string         `toml:"name"`
	Port     uint16         `toml:"port"`
	Started  toml.LocalDate `toml:"started"`
	Database struct {
		URL      string `toml:"url"`
		PoolSize int    `toml:"pool_size"`
	} `toml:"database"`
}

func main() {
	var cfg Config
	if err := toml.Unmarshal([]byte(config), &cfg); err != nil {
		panic(err)
	}
	fmt.Println(cfg.Name, cfg.Port, cfg.Started)         // billing 8080 2026-01-15
	fmt.Println(cfg.Database.URL, cfg.Database.PoolSize) // postgres://localhost/billing 10
}
```

</div>
</div>

## YAML: powerful, and full of guesses

YAML is readable and supports comments, which is why infrastructure tools love it. It also infers types from how values look, and different libraries follow different versions of the rules. The same document below gives different answers in different languages.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import yaml          # PyYAML implements YAML 1.1

DOC = """
country: NO
version: 3.10
zip: 01234
quoted: "NO"
"""

if __name__ == "__main__":
    data = yaml.safe_load(DOC)       # never yaml.load on untrusted input
    print(data)
    # {'country': False, 'version': 3.1, 'zip': 668, 'quoted': 'NO'}
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use serde::Deserialize;

const DOC: &str = r#"
country: NO
version: 3.10
zip: 01234
quoted: "NO"
"#;

// Decoding into typed fields removes the guessing: a String field gets a string.
#[derive(Debug, Deserialize)]
struct Doc {
    country: String,
    version: String,
    zip: String,
    quoted: String,
}

fn main() {
    let untyped: yaml_serde::Value = yaml_serde::from_str(DOC).unwrap();
    println!("{:?}", untyped["country"]); // String("NO")
    println!("{:?}", untyped["version"]); // Number(3.1)
    let typed: Doc = yaml_serde::from_str(DOC).unwrap();
    println!("{:?}", typed);
    // Doc { country: "NO", version: "3.10", zip: "01234", quoted: "NO" }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"

	"go.yaml.in/yaml/v3"
)

const doc = `
country: NO
version: 3.10
zip: 01234
quoted: "NO"
`

func main() {
	var untyped map[string]any
	if err := yaml.Unmarshal([]byte(doc), &untyped); err != nil {
		panic(err)
	}
	fmt.Printf("%#v %#v %#v\n", untyped["country"], untyped["version"], untyped["zip"]) // "NO" 3.1 668

	var typed struct {
		Country string `yaml:"country"`
		Version string `yaml:"version"`
		Zip     string `yaml:"zip"`
	}
	yaml.Unmarshal([]byte(doc), &typed)
	fmt.Printf("%+v\n", typed) // {Country:NO Version:3.10 Zip:01234}
}
```

</div>
</div>

So: PyYAML reads `NO` as `false`, while the Rust and Go libraries follow YAML 1.2 and keep it a string. All three read `3.10` as the number 3.1, and Python and Go read `01234` as an octal number, 668. The fix is the same everywhere: quote strings that could look like something else (`"NO"`, `"3.10"`, `"01234"`), and decode into typed fields so the library doesn't have to guess.

## How the three compare

| | Python | Rust | Go |
| --- | --- | --- | --- |
| CSV | `csv` (standard library) | `csv` crate | `encoding/csv` |
| JSON | `json` | `serde_json` | `encoding/json` |
| TOML | `tomllib` (read), `tomli-w` (write) | `toml` | `github.com/pelletier/go-toml/v2` |
| YAML | PyYAML (`safe_load`) | `yaml_serde` (successor to the archived `serde_yaml`) | `go.yaml.in/yaml/v3` |
| Typed decoding | Dataclasses by hand, or Pydantic | `#[derive(Deserialize)]` | Struct tags |
| Unknown fields | You decide | Ignored; `deny_unknown_fields` | Ignored; `DisallowUnknownFields` |
| Missing fields | You decide | Error unless `#[serde(default)]` | Left at the zero value, silently |

## Mistakes that bite

- **Opening CSV files without `newline=""` in Python.** Quoted fields containing newlines get mangled, and on Windows you get blank rows between records.
- **Letting a spreadsheet touch your CSV.** Excel turns `0123` into `123`, long IDs into `1.23E+15`, and some strings into dates. Validate files that went through a spreadsheet.
- **Missing fields that silently become zero in Go.** `{"age": 0}` and `{}` decode identically into an `int`. Use a pointer (`*int`) or a separate presence check when "missing" matters.
- **Big integers in JSON.** IDs above 2⁵³ lose precision in JavaScript and in any decoder that uses floats (Go's `map[string]any` does). Send them as strings, or use `json.Decoder.UseNumber()` in Go.
- **`yaml.load` in Python.** The full loader can construct arbitrary Python objects from tagged YAML. Always use `safe_load` for anything you didn't write.
- **YAML's implicit types.** `NO` becomes `false`, `3.10` becomes `3.1`, `01234` can become 668 (octal) in YAML 1.1 libraries. Quote values, or decode into typed fields.
- **Rewriting a config file and losing its comments.** Parsing and re-serializing drops comments and formatting in all of these libraries. Use a format-preserving editor (`tomlkit`, `toml_edit`, `ruamel.yaml`) if humans maintain the file.

## Choosing a format

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fits

- **CSV:** flat tables, spreadsheet exchange, big exports you stream.
- **JSON:** API payloads, data shared between languages, nested records.
- **NDJSON:** logs and event streams, anything appended to over time.
- **TOML:** application config edited by people.
- **YAML:** config for tools that already expect it (CI, Kubernetes), with quoted strings.

</div>
<div class="verdict-no" markdown="1">
### Look elsewhere when

- Data is large and analytical: Parquet or Arrow store typed columns compactly.
- Speed and size between services matter: Protocol Buffers or MessagePack.
- You need many concurrent writers or queries: SQLite instead of a file you rewrite.
- Humans hand-edit deeply nested data: consider whether a smaller config would do.

</div>
</div>

## Check yourself

<details class="check">
<summary>Why decode JSON into a struct or dataclass instead of a generic dict or map?</summary>
<p>The decoder checks types and required fields once, at the boundary, and reports problems there. With a generic map every use has to check again, and a wrong type shows up far from where the bad data came in.</p>
</details>

<details class="check">
<summary>A YAML file has <code>debug: off</code>. What does PyYAML give you, and how do you avoid surprises?</summary>
<p>The boolean False, because YAML 1.1 treats on/off/yes/no as booleans. Quote the value if you mean the string, and decode into a typed field so the intent is explicit.</p>
</details>

<details class="check">
<summary>Why can an NDJSON file of any size be processed with constant memory, but a JSON array of the same records can't (with a normal parser)?</summary>
<p>Each NDJSON line is a complete document you can parse and discard. A normal JSON parser has to read the whole array before it returns it; only special streaming parsers avoid that.</p>
</details>

<details class="check">
<summary>A Go struct has <code>Age int</code>. The JSON has no "age" key. What happens?</summary>
<p>Decoding succeeds and Age is 0, the same as if the JSON had "age": 0. Use *int, or check presence separately, if the difference matters.</p>
</details>
