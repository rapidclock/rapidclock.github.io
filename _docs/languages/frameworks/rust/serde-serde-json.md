---
title: Serde + Serde JSON
description: Turning Rust types into JSON and back with serde. Derive macros, field renaming, defaults and optional fields, tagged enums, rejecting unknown fields, and keeping the wire format separate from your domain types.
permalink: /languages/frameworks/rust/serde-serde-json/
level: Intermediate
time: 25 min
prereqs:
  - /languages/file-formats/
next:
  - /languages/frameworks/rust/tower-axum/
  - /languages/frameworks/rust/reqwest/
requires:
  rust: [serde+derive, serde_json]
---

## What it's for

Serde is how Rust programs read and write structured data. You describe the shape once, on your own types, with `#[derive(Serialize, Deserialize)]`, and serde generates the code to convert them to and from any supported format: JSON with `serde_json`, plus TOML, YAML, CSV, MessagePack and many more through other crates. The [file formats guide](/languages/file-formats/) shows serde reading four formats; this page goes deeper into controlling the mapping.

## The mental model

**Serde is two halves.** The *data model* side is your type: deriving `Serialize` and `Deserialize` teaches serde how to walk it. The *format* side is a crate like `serde_json`, which knows how to write and read that walk as JSON text. Neither half knows about the other, which is why one derive works for every format.

**Deserialising is validating.** `serde_json::from_str::<Order>(text)` either returns a fully-formed `Order` or an error that says which field was wrong and where. Missing fields, wrong types and invalid enum values are all caught at the boundary, so the rest of your program never sees half-valid data.

**Attributes adjust the mapping.** `#[serde(...)]` attributes on the type or its fields change names (`rename_all = "camelCase"`), supply defaults (`default`), skip fields (`skip_serializing_if`), reject surprises (`deny_unknown_fields`) and choose how enums appear in JSON (`tag = "type"`).

**`serde_json::Value` is the escape hatch.** When the shape really is unknown, deserialise into `Value`, a JSON tree you can index like `v["items"][0]["name"]`. Prefer typed structs whenever you know the shape: the compiler then checks your code against it.

## A complete example

An API that receives events from a JavaScript client. The JSON uses camelCase, some fields are optional or have defaults, and the event kind decides which other fields exist. Serde maps all of that onto idiomatic Rust types, rejects invalid input with a precise error, and writes JSON back out.

```rust
// Cargo.toml: serde = { version = "1", features = ["derive"] }, serde_json = "1"
use serde::{Deserialize, Serialize};

#[derive(Debug, Serialize, Deserialize, PartialEq)]
#[serde(rename_all = "camelCase", deny_unknown_fields)]
struct Envelope {
    event_id: String, // "eventId" in JSON
    #[serde(default = "default_version")]
    schema_version: u32, // missing → 1
    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    tags: Vec<String>, // missing → empty; omitted from output when empty
    event: Event,
}

fn default_version() -> u32 {
    1
}

// "type" picks the variant; the other fields belong to that variant.
#[derive(Debug, Serialize, Deserialize, PartialEq)]
#[serde(tag = "type", rename_all = "snake_case")]
enum Event {
    OrderPlaced { order_id: u64, total_cents: u64 },
    OrderCancelled { order_id: u64, reason: Option<String> },
    Ping,
}

fn main() -> Result<(), serde_json::Error> {
    let incoming = [
        r#"{"eventId": "e1", "event": {"type": "order_placed", "order_id": 17, "total_cents": 5990}}"#,
        r#"{"eventId": "e2", "schemaVersion": 2, "tags": ["mobile"], "event": {"type": "order_cancelled", "order_id": 17}}"#,
        r#"{"eventId": "e3", "event": {"type": "ping"}}"#,
    ];
    for text in incoming {
        let env: Envelope = serde_json::from_str(text)?;
        match &env.event {
            Event::OrderPlaced { order_id, total_cents } => {
                println!("{}: order {order_id} placed, {}.{:02}", env.event_id, total_cents / 100, total_cents % 100)
            }
            Event::OrderCancelled { order_id, reason } => {
                println!("{}: order {order_id} cancelled ({}), v{}", env.event_id, reason.as_deref().unwrap_or("no reason"), env.schema_version)
            }
            Event::Ping => println!("{}: ping", env.event_id),
        }
    }

    // Writing JSON back out: the same attributes apply in reverse.
    let out = Envelope {
        event_id: "e4".into(),
        schema_version: 1,
        tags: vec![],
        event: Event::OrderPlaced { order_id: 18, total_cents: 1200 },
    };
    println!("{}", serde_json::to_string(&out)?);

    // Invalid input fails at the boundary, with a precise message.
    let bad = [
        r#"{"eventId": "e5", "event": {"type": "order_placed", "order_id": "17", "total_cents": 1}}"#,
        r#"{"eventId": "e6", "event": {"type": "refund"}}"#,
        r#"{"eventId": "e7", "priority": "high", "event": {"type": "ping"}}"#,
    ];
    for text in bad {
        if let Err(e) = serde_json::from_str::<Envelope>(text) {
            println!("rejected: {e}");
        }
    }

    // When the shape is unknown, Value is a JSON tree you can explore.
    let v: serde_json::Value = serde_json::from_str(r#"{"items": [{"name": "tokio"}]}"#)?;
    println!("first item: {}", v["items"][0]["name"]);
    Ok(())
}
// e1: order 17 placed, 59.90
// e2: order 17 cancelled (no reason), v2
// e3: ping
// {"eventId":"e4","schemaVersion":1,"event":{"type":"order_placed","order_id":18,"total_cents":1200}}
// rejected: invalid type: string "17", expected u64 at line 1 column 88
// rejected: unknown variant `refund`, expected one of `order_placed`, `order_cancelled`, `ping` at line 1 column 44
// rejected: unknown field `priority`, expected one of `eventId`, `schemaVersion`, `tags`, `event` at line 1 column 28
// first item: "tokio"
```

Things to notice:

- **`Option<String>`** fields are allowed to be missing and become `None`; everything else is required unless it has `default`.
- **The tag lives inside the event object**, so the `"type"` field decides which other fields the event must have.
- **`deny_unknown_fields`** caught the unexpected `priority` field. Without it, unknown fields are silently ignored, which is more forgiving when clients are newer than the server. Serde doesn't guess types either: the string `"17"` is rejected where a number is expected.
- **The error messages name the problem.** With `serde_path_to_error`, they also give the exact path (`items[3].price`), which helps with large documents.

## Mistakes that bite

- **Using your domain types as the wire format.** Renaming a field in Rust silently changes your public JSON API. For anything external, keep separate "DTO" structs for the wire, and convert to and from your domain types (`impl From<OrderDto> for Order`). Then the API can stay stable while the code evolves.
- **Floats for money.** `f64` can't represent 0.1 exactly. Use integer cents (`u64`), or a decimal crate with serde support.
- **Large integers and JavaScript.** JSON numbers above 2^53 lose precision in JavaScript clients. Send IDs like that as strings (`#[serde(with = "...")]` or a `String` field).
- **`#[serde(flatten)]` together with `deny_unknown_fields`.** Serde doesn't support the combination: depending on where you put the attribute, it either rejects valid input or silently accepts unknown fields. Pick one, or nest the inner type under its own key as the example does.
- **Untagged enums as the first resort.** `#[serde(untagged)]` tries each variant in order and reports a vague "data did not match any variant" error. Prefer a tag field when you control the format.
- **`unwrap()` on `from_str` in servers.** Bad input from a client is normal, not a bug. Return the error as a 400 response instead of panicking.
- **Forgetting the `derive` feature.** `#[derive(Serialize)]` needs `serde = { version = "1", features = ["derive"] }`; without it the derive macros don't exist.

## When to use it

Any time Rust code reads or writes structured data: JSON APIs (Axum and reqwest use serde directly), config files, message queues, caches, and files on disk. Derive on plain data types and use attributes to match an existing format; write a manual `Serialize`/`Deserialize` implementation only for the rare type whose format can't be expressed with attributes.

## Alternatives

| Option | Choose it when |
| --- | --- |
| `serde_json::Value` | The structure is genuinely dynamic, or you only need a couple of fields from a big document |
| `simd-json`, `sonic-rs` | JSON parsing speed is a measured bottleneck (serde-compatible APIs) |
| `miniserde`, `nanoserde` | Compile time and binary size matter more than features |
| `prost` (Protocol Buffers), `rkyv`, `bincode` | Services talk to each other and don't need human-readable messages: smaller and faster than JSON |
| Other serde formats (`toml`, `yaml_serde`, `csv`, `rmp-serde`) | Same derives, different format |

## Check yourself

<details class="check">
<summary>A field is declared as reason: Option&lt;String&gt;. What happens when the JSON omits it, and when it's "reason": null?</summary>
<p>Both deserialise to None. Option fields are allowed to be missing or null. A plain String field would make either case an error.</p>
</details>

<details class="check">
<summary>What does #[serde(tag = "type")] change about how an enum looks in JSON?</summary>
<p>The variant name becomes a "type" field inside the object, next to the variant's own fields: {"type": "order_placed", "order_id": 17}. Without it, serde uses the externally tagged form: {"OrderPlaced": {"order_id": 17}}.</p>
</details>

<details class="check">
<summary>Why keep separate wire structs instead of deriving Serialize on your domain types?</summary>
<p>The JSON format is a contract with other programs. If it's derived from domain types, renaming a field or changing a type in your code changes the contract by accident. Separate structs make every change to the format deliberate.</p>
</details>
