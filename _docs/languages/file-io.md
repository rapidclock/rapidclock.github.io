---
title: Reading and Writing Files
description: Files in Python, Rust and Go, from opening and closing to streaming large files, binary data, safe saves that survive a crash, and portable paths. Includes what buffering, flush and fsync really do.
level: Beginner
time: 25 min
prereqs:
  - /languages/basic-syntax-cheatsheet/
next:
  - /languages/file-formats/
  - /languages/tcp-streams/
---

## Why it matters

Reading a file is easy until it isn't. The bugs that show up in production are rarely "couldn't open the file". They're a config file saved half-written because the program crashed mid-save, log lines missing after a crash, a 10 GB file loaded into memory at once, text that turns into `Ã©` on another machine, or a path that works on a Mac and fails on Windows.

Each of those comes from one of a few ideas: files are bytes, text is bytes plus an encoding, writes pass through buffers before they reach the disk, and the operating system only promises what you explicitly ask it to. This page builds those ideas up, then shows the everyday operations in all three languages.

## The mental model

### Step 1: A file is a sequence of bytes

The operating system stores bytes and nothing else. "Text" is an agreement about how those bytes map to characters: an **encoding**. UTF-8 is the near-universal choice today, where ASCII characters take one byte and others take two to four.

The languages differ in how much they check:

- **Python** has separate types: `bytes` for raw data and `str` for text. Opening in text mode decodes for you, using the encoding you pass. If you don't pass one, it uses the system default, which is not UTF-8 on every machine (Windows in particular). Always pass `encoding="utf-8"`.
- **Rust** `String` must be valid UTF-8. `read_to_string` fails on invalid bytes instead of guessing. Raw data is `Vec<u8>`.
- **Go** strings are just bytes with no check. Decoding happens when you range over runes or call `utf8` functions.

### Step 2: Open, use, close

Opening a file gives you a **handle**, a numbered resource the operating system lends your process. There's a limit on how many you can hold, and a write isn't complete until the handle is closed or flushed. So closing reliably, even when an error happens halfway, matters. Python uses `with` blocks, Rust closes when the `File` value goes out of scope, and Go uses `defer f.Close()`.

### Step 3: Writes are buffered, twice

Every call into the operating system costs time, so libraries collect small writes in a **buffer** in your program's memory and hand them to the OS in bigger chunks. The OS then keeps the data in its own memory, the **page cache**, and writes it to the disk later, when convenient.

So after `write()` returns, your data may be in your program's buffer, in the OS's memory, or on the disk. **Flush** moves it from your buffer to the OS. **fsync** asks the OS to put it on the disk and waits until it's there. Closing a file flushes it but does not fsync it. The visual below shows what each kind of failure loses.

### Step 4: Saving safely means never overwriting in place

If a program crashes halfway through rewriting `config.json`, the file is left half old and half new. The safe pattern is: write the new content to a temporary file *in the same directory*, fsync it, then **rename** it over the old file. On the same file system, rename is atomic: readers see either the whole old file or the whole new one, never a mixture.

### Step 5: Stream what might be big

`read()` with no limit loads the whole file into memory. That's fine for a config file and fatal for a 20 GB log. Reading **line by line** or in fixed-size chunks uses a small, constant amount of memory however big the file is. When in doubt, stream.

### Step 6: Build paths, don't concatenate them

Windows separates folders with `\`, everything else with `/`, and file names can contain spaces and Unicode. Joining strings by hand breaks on someone's machine. Use the path type: Python's `pathlib.Path`, Rust's `std::path::Path`/`PathBuf`, Go's `path/filepath` (not the `path` package, which is for URLs).

## Try it yourself

{% include viz.html type="io-buffer" %}

Worth trying:

1. Run the default. Five writes cost one system call, and the last line is still in the program's buffer.
2. Press **Program crashes**. The buffered bytes are gone; everything the OS had survives.
3. Run again, press **Flush**, then **Power cut**. Flushing wasn't enough: only fsync protects against losing power.
4. Switch to **Unbuffered**. Nothing waits in your program, but every write costs a system call.

## Read and write a whole file

For small files, read or write everything at once. Note the explicit encoding in Python and the error for a missing file.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import tempfile
from pathlib import Path

if __name__ == "__main__":
    folder = Path(tempfile.mkdtemp())
    notes = folder / "notes.txt"

    notes.write_text("first line\nsecond line\n", encoding="utf-8")   # create or overwrite
    with notes.open("a", encoding="utf-8") as f:                        # append
        f.write("café ☕\n")

    text = notes.read_text(encoding="utf-8")
    print(text.splitlines())        # ['first line', 'second line', 'café ☕']
    print(len(notes.read_bytes()))  # 33: 'é' is 2 bytes in UTF-8 and '☕' is 3

    try:
        (folder / "missing.txt").read_text(encoding="utf-8")
    except FileNotFoundError as err:
        print("not found:", Path(err.filename).name)   # not found: missing.txt
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::fs::{self, OpenOptions};
use std::io::{ErrorKind, Write};

fn main() -> std::io::Result<()> {
    let folder = std::env::temp_dir().join(format!("files-demo-{}", std::process::id()));
    fs::create_dir_all(&folder)?;
    let notes = folder.join("notes.txt");

    fs::write(&notes, "first line\nsecond line\n")?; // create or overwrite
    let mut f = OpenOptions::new().append(true).open(&notes)?;
    writeln!(f, "café ☕")?;
    drop(f); // closes the file (it would close at the end of scope anyway)

    let text = fs::read_to_string(&notes)?; // errors if not valid UTF-8
    println!("{:?}", text.lines().collect::<Vec<_>>()); // ["first line", "second line", "café ☕"]
    println!("{}", fs::read(&notes)?.len()); // 33

    match fs::read_to_string(folder.join("missing.txt")) {
        Err(e) if e.kind() == ErrorKind::NotFound => println!("not found: missing.txt"),
        Err(e) => return Err(e),
        Ok(_) => {}
    }
    fs::remove_dir_all(&folder)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"errors"
	"fmt"
	"io/fs"
	"os"
	"path/filepath"
	"strings"
)

func main() {
	folder, err := os.MkdirTemp("", "files-demo")
	if err != nil {
		panic(err)
	}
	defer os.RemoveAll(folder)
	notes := filepath.Join(folder, "notes.txt")

	if err := os.WriteFile(notes, []byte("first line\nsecond line\n"), 0o644); err != nil {
		panic(err)
	}
	f, err := os.OpenFile(notes, os.O_APPEND|os.O_WRONLY, 0)
	if err != nil {
		panic(err)
	}
	fmt.Fprintln(f, "café ☕")
	if err := f.Close(); err != nil { // Close can report a failed write
		panic(err)
	}

	data, _ := os.ReadFile(notes)
	fmt.Printf("%q\n", strings.Split(strings.TrimSpace(string(data)), "\n")) // ["first line" "second line" "café ☕"]
	fmt.Println(len(data))                                                   // 33

	_, err = os.ReadFile(filepath.Join(folder, "missing.txt"))
	if errors.Is(err, fs.ErrNotExist) {
		fmt.Println("not found: missing.txt")
	}
}
```

</div>
</div>

## Stream a large file line by line

Count the lines that mention `ERROR` without ever holding the whole file in memory. The example writes a 100,000-line file first so it can run anywhere.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import tempfile
from pathlib import Path

if __name__ == "__main__":
    log = Path(tempfile.mkdtemp()) / "app.log"
    with log.open("w", encoding="utf-8") as f:
        for i in range(100_000):
            f.write(f"{i} {'ERROR' if i % 1000 == 0 else 'INFO'} request handled\n")

    errors = 0
    with log.open(encoding="utf-8") as f:
        for line in f:                 # reads one buffered chunk at a time
            if "ERROR" in line:
                errors += 1
    print(errors)                      # 100
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::fs::File;
use std::io::{BufRead, BufReader, BufWriter, Write};

fn main() -> std::io::Result<()> {
    let path = std::env::temp_dir().join(format!("app-{}.log", std::process::id()));
    {
        // BufWriter batches small writes; without it, each writeln! is a system call.
        let mut w = BufWriter::new(File::create(&path)?);
        for i in 0..100_000 {
            writeln!(w, "{i} {} request handled", if i % 1000 == 0 { "ERROR" } else { "INFO" })?;
        }
        w.flush()?; // surface write errors here instead of losing them in Drop
    }

    let reader = BufReader::new(File::open(&path)?);
    let mut errors = 0;
    for line in reader.lines() {
        if line?.contains("ERROR") {
            errors += 1;
        }
    }
    println!("{errors}"); // 100
    std::fs::remove_file(&path)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bufio"
	"fmt"
	"os"
	"path/filepath"
	"strings"
)

func main() {
	dir, _ := os.MkdirTemp("", "stream-demo")
	defer os.RemoveAll(dir)
	path := filepath.Join(dir, "app.log")

	out, _ := os.Create(path)
	w := bufio.NewWriter(out)
	for i := 0; i < 100_000; i++ {
		level := "INFO"
		if i%1000 == 0 {
			level = "ERROR"
		}
		fmt.Fprintf(w, "%d %s request handled\n", i, level)
	}
	w.Flush() // without this, the last chunk never reaches the file
	out.Close()

	in, _ := os.Open(path)
	defer in.Close()
	sc := bufio.NewScanner(in) // lines up to 64 KB by default; see sc.Buffer
	errors := 0
	for sc.Scan() {
		if strings.Contains(sc.Text(), "ERROR") {
			errors++
		}
	}
	if err := sc.Err(); err != nil {
		panic(err)
	}
	fmt.Println(errors) // 100
}
```

</div>
</div>

## Binary data

Raw bytes, read in exact amounts. Here: check whether a file starts with the 8-byte PNG signature, the "magic number" many file formats begin with.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import tempfile
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

if __name__ == "__main__":
    folder = Path(tempfile.mkdtemp())
    (folder / "a.png").write_bytes(PNG_MAGIC + bytes(16))
    (folder / "b.txt").write_bytes(b"hello")

    for name in ("a.png", "b.txt"):
        with open(folder / name, "rb") as f:      # "b": bytes, no decoding
            head = f.read(8)                      # may return fewer bytes at the end
        print(name, head == PNG_MAGIC, head[:4])
    # a.png True b'\x89PNG'
    # b.txt False b'hell'
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::fs::{self, File};
use std::io::Read;

const PNG_MAGIC: &[u8; 8] = b"\x89PNG\r\n\x1a\n";

fn is_png(path: &std::path::Path) -> std::io::Result<bool> {
    let mut head = [0u8; 8];
    match File::open(path)?.read_exact(&mut head) {
        Ok(()) => Ok(&head == PNG_MAGIC),
        Err(e) if e.kind() == std::io::ErrorKind::UnexpectedEof => Ok(false), // shorter than 8 bytes
        Err(e) => Err(e),
    }
}

fn main() -> std::io::Result<()> {
    let dir = std::env::temp_dir().join(format!("bin-demo-{}", std::process::id()));
    fs::create_dir_all(&dir)?;
    let mut png = PNG_MAGIC.to_vec();
    png.extend([0u8; 16]);
    fs::write(dir.join("a.png"), png)?;
    fs::write(dir.join("b.txt"), b"hello")?;

    for name in ["a.png", "b.txt"] {
        println!("{name} {}", is_png(&dir.join(name))?);
    }
    // a.png true
    // b.txt false
    fs::remove_dir_all(dir)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bytes"
	"fmt"
	"io"
	"os"
	"path/filepath"
)

var pngMagic = []byte("\x89PNG\r\n\x1a\n")

func isPNG(path string) (bool, error) {
	f, err := os.Open(path)
	if err != nil {
		return false, err
	}
	defer f.Close()
	head := make([]byte, 8)
	if _, err := io.ReadFull(f, head); err != nil { // f.Read may return fewer bytes
		if err == io.ErrUnexpectedEOF || err == io.EOF {
			return false, nil
		}
		return false, err
	}
	return bytes.Equal(head, pngMagic), nil
}

func main() {
	dir, _ := os.MkdirTemp("", "bin-demo")
	defer os.RemoveAll(dir)
	os.WriteFile(filepath.Join(dir, "a.png"), append(pngMagic, make([]byte, 16)...), 0o644)
	os.WriteFile(filepath.Join(dir, "b.txt"), []byte("hello"), 0o644)

	for _, name := range []string{"a.png", "b.txt"} {
		ok, err := isPNG(filepath.Join(dir, name))
		fmt.Println(name, ok, err)
	}
	// a.png true <nil>
	// b.txt false <nil>
}
```

</div>
</div>

## Save a file safely

The atomic-replace pattern: temporary file in the same folder, fsync, rename. A crash at any moment leaves either the old file or the new one, never a torn mix.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import os
import tempfile
from pathlib import Path


def atomic_write(path: Path, text: str) -> None:
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()                 # program buffer -> OS
            os.fsync(f.fileno())      # OS -> disk
        os.replace(tmp, path)         # atomic on the same file system
    except BaseException:
        os.unlink(tmp)
        raise


if __name__ == "__main__":
    config = Path(tempfile.mkdtemp()) / "config.json"
    atomic_write(config, '{"version": 1}')
    atomic_write(config, '{"version": 2}')
    print(config.read_text(encoding="utf-8"))           # {"version": 2}
    print(sorted(p.name for p in config.parent.iterdir()))   # ['config.json']: no temp files left
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::fs::{self, File};
use std::io::Write;
use std::path::Path;

fn atomic_write(path: &Path, text: &str) -> std::io::Result<()> {
    let tmp = path.with_extension(format!("tmp{}", std::process::id()));
    let result = (|| {
        let mut f = File::create(&tmp)?;
        f.write_all(text.as_bytes())?;
        f.sync_all()?; // fsync: OS -> disk
        fs::rename(&tmp, path) // atomic on the same file system
    })();
    if result.is_err() {
        let _ = fs::remove_file(&tmp);
    }
    result
}

fn main() -> std::io::Result<()> {
    let dir = std::env::temp_dir().join(format!("atomic-demo-{}", std::process::id()));
    fs::create_dir_all(&dir)?;
    let config = dir.join("config.json");
    atomic_write(&config, r#"{"version": 1}"#)?;
    atomic_write(&config, r#"{"version": 2}"#)?;
    println!("{}", fs::read_to_string(&config)?); // {"version": 2}
    println!("{}", fs::read_dir(&dir)?.count()); // 1: no temp files left
    fs::remove_dir_all(dir)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"os"
	"path/filepath"
)

func atomicWrite(path string, data []byte) (err error) {
	tmp, err := os.CreateTemp(filepath.Dir(path), "."+filepath.Base(path)+".*")
	if err != nil {
		return err
	}
	defer func() {
		if err != nil {
			os.Remove(tmp.Name())
		}
	}()
	if _, err = tmp.Write(data); err != nil {
		tmp.Close()
		return err
	}
	if err = tmp.Sync(); err != nil { // fsync: OS -> disk
		tmp.Close()
		return err
	}
	if err = tmp.Close(); err != nil {
		return err
	}
	return os.Rename(tmp.Name(), path) // atomic on the same file system
}

func main() {
	dir, _ := os.MkdirTemp("", "atomic-demo")
	defer os.RemoveAll(dir)
	config := filepath.Join(dir, "config.json")
	atomicWrite(config, []byte(`{"version": 1}`))
	atomicWrite(config, []byte(`{"version": 2}`))
	data, _ := os.ReadFile(config)
	entries, _ := os.ReadDir(dir)
	fmt.Println(string(data)) // {"version": 2}
	fmt.Println(len(entries)) // 1: no temp files left
}
```

</div>
</div>

For full durability on Linux, also fsync the *directory* after the rename, so the new directory entry itself is on disk. Databases do this; for most application config files the pattern above is enough.

## Paths and folders

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import tempfile
from pathlib import Path

if __name__ == "__main__":
    root = Path(tempfile.mkdtemp())
    report = root / "reports" / "2026" / "summary.final.csv"   # / joins paths
    report.parent.mkdir(parents=True, exist_ok=True)           # like mkdir -p
    report.write_text("a,b\n", encoding="utf-8")

    print(report.name, report.stem, report.suffix)   # summary.final.csv summary.final .csv
    print(report.relative_to(root).as_posix())       # reports/2026/summary.final.csv
    print([p.name for p in root.rglob("*.csv")])     # ['summary.final.csv']
    print(report.with_suffix(".json").name)          # summary.final.json
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::fs;
use std::path::PathBuf;

fn main() -> std::io::Result<()> {
    let root = std::env::temp_dir().join(format!("paths-demo-{}", std::process::id()));
    let report: PathBuf = root.join("reports").join("2026").join("summary.final.csv");
    fs::create_dir_all(report.parent().unwrap())?; // like mkdir -p
    fs::write(&report, "a,b\n")?;

    // Paths are not always valid UTF-8, so these return Option<&OsStr>.
    let name = report.file_name().unwrap().to_string_lossy();
    let stem = report.file_stem().unwrap().to_string_lossy();
    let ext = report.extension().unwrap().to_string_lossy();
    println!("{name} {stem} {ext}"); // summary.final.csv summary.final csv
    println!("{}", report.strip_prefix(&root).unwrap().display()); // reports/2026/summary.final.csv
    println!("{}", report.with_extension("json").file_name().unwrap().to_string_lossy()); // summary.final.json
    fs::remove_dir_all(root)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"io/fs"
	"os"
	"path/filepath"
	"strings"
)

func main() {
	root, _ := os.MkdirTemp("", "paths-demo")
	defer os.RemoveAll(root)
	report := filepath.Join(root, "reports", "2026", "summary.final.csv")
	os.MkdirAll(filepath.Dir(report), 0o755) // like mkdir -p
	os.WriteFile(report, []byte("a,b\n"), 0o644)

	name := filepath.Base(report)
	ext := filepath.Ext(report)
	fmt.Println(name, strings.TrimSuffix(name, ext), ext) // summary.final.csv summary.final .csv
	rel, _ := filepath.Rel(root, report)
	fmt.Println(filepath.ToSlash(rel)) // reports/2026/summary.final.csv

	filepath.WalkDir(root, func(p string, d fs.DirEntry, err error) error {
		if err == nil && !d.IsDir() && filepath.Ext(p) == ".csv" {
			fmt.Println(d.Name()) // summary.final.csv
		}
		return nil
	})
}
```

</div>
</div>

## How the three compare

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Read whole file | `Path.read_text(encoding=...)` | `fs::read_to_string` | `os.ReadFile` |
| Write whole file | `Path.write_text` | `fs::write` | `os.WriteFile` |
| Close reliably | `with` block | Automatic at end of scope (`Drop`) | `defer f.Close()` |
| Buffered by default? | Yes | No: wrap in `BufReader`/`BufWriter` | No: wrap in `bufio` |
| Line by line | `for line in f` | `BufReader::lines()` | `bufio.Scanner` |
| fsync | `os.fsync(f.fileno())` | `File::sync_all()` | `File.Sync()` |
| Atomic replace | `os.replace` | `fs::rename` | `os.Rename` |
| Paths | `pathlib.Path` | `Path`, `PathBuf` | `path/filepath` |
| Invalid UTF-8 text | `UnicodeDecodeError` | Error from `read_to_string` | Not checked |

## Mistakes that bite

- **Leaving out `encoding=` in Python.** The default depends on the machine. A file written on Linux can fail to read on Windows. Pass `encoding="utf-8"` every time.
- **Unbuffered writes in a loop in Rust or Go.** `writeln!` on a bare `File`, or `fmt.Fprintf` on an `*os.File`, is a system call per line. Wrapping in `BufWriter` or `bufio.Writer` is often 10 to 100 times faster.
- **Forgetting to flush a buffered writer.** Go's `bufio.Writer` silently drops whatever is still buffered if you never call `Flush`. Rust's `BufWriter` flushes on drop but swallows any error, so call `flush()` yourself.
- **Ignoring the error from `Close` in Go.** For files you wrote, `Close` can be the call that reports the failed write, for example a full disk.
- **Assuming one `read` fills the buffer.** A read may return fewer bytes than you asked for. Use `read_exact` / `io.ReadFull` when you need an exact amount.
- **Overwriting important files in place.** A crash or a full disk mid-write leaves a corrupt file. Use the atomic-replace pattern.
- **`bufio.Scanner` and long lines.** Lines over 64 KB stop the scan with an error you have to check for with `sc.Err()`. Raise the limit with `sc.Buffer`, or use `bufio.Reader.ReadString`.
- **Using Go's `path` package for file paths.** It always uses `/`. `path/filepath` uses the right separator for the OS.

## Choosing how to read

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Read it all at once when

- The file is small and bounded: config, templates, test fixtures.
- You need random access to the whole content, such as parsing a JSON document.

</div>
<div class="verdict-no" markdown="1">
### Stream it when

- The size isn't under your control: logs, uploads, exports, data dumps.
- You only need one pass: counting, filtering, converting.
- You want to start producing output before the input ends.
- For random access into a huge file, consider memory-mapping it instead.

</div>
</div>

## Check yourself

<details class="check">
<summary>Your program writes a log line, then crashes. The line isn't in the file. Why, and what fixes it?</summary>
<p>The line was still in the program's write buffer, which disappeared with the process. Flush after important writes (or use line buffering for logs) so the OS has the data before a crash.</p>
</details>

<details class="check">
<summary>What does fsync protect against that flush doesn't?</summary>
<p>Losing power or the operating system crashing. Flush hands data to the OS, which keeps it in memory for a while. fsync waits until the OS has written it to the disk.</p>
</details>

<details class="check">
<summary>Why must the temporary file in the atomic-write pattern be in the same directory as the target?</summary>
<p>Rename is only atomic within one file system. A temp file in /tmp may be on a different file system, where "rename" becomes a copy followed by a delete, which can be interrupted halfway.</p>
</details>

<details class="check">
<summary>A file has 3 characters, "aé☕". How many bytes is it in UTF-8?</summary>
<p>6: one for "a", two for "é", three for "☕".</p>
</details>
