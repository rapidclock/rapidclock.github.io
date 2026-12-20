---
title: "TCP Streams: Clients, Servers and Framing"
description: How a TCP connection really behaves, in Python, Rust and Go. Why one send is not one receive, how to frame messages with newlines or length prefixes, and how timeouts and half-close keep a connection from hanging.
level: Intermediate
time: 35 min
prereqs:
  - /languages/file-io/
next:
  - /languages/http-client/
  - /languages/general/async-io/
---

## Why it matters

Almost everything your programs say over a network rides on TCP: HTTP, database drivers, Redis, SMTP, SSH, gRPC. Most of the time a library hides it. The moment you write your own protocol, debug a driver, or wonder why a request hangs forever, you need to know what TCP actually promises and what it doesn't.

It promises one thing: the bytes you send arrive, in order, without gaps or duplicates, or you get an error. It does **not** promise that they arrive in the same pieces you sent them in. Almost every TCP bug in application code comes from forgetting that.

## The mental model

### Step 1: A connection is two pipes of bytes

Once connected, each side has a pipe it writes into and a pipe it reads from. Bytes come out of the other end in the order they went in. Like a file opened for [reading and writing](/languages/file-io/), it has no idea what the bytes mean. Unlike a file, the reader can't see how much is "left": the other side might send more at any moment, or never.

### Step 2: A server listens, a client connects

The server binds to an address and a port (say `127.0.0.1:9000`) and **listens**. Each client that **connects** gets its own new connection, handed to the server by **accept**. The listening socket itself never carries data. It only produces connections, so a server usually loops: accept, hand the connection to a thread or task, accept again.

Bind to `127.0.0.1` to accept only connections from the same machine. Bind to `0.0.0.0` to accept them from anywhere the network allows. Binding to port `0` asks the operating system for any free port, which is handy for tests.

### Step 3: Writes and reads don't line up

When you write `"hello"` and then `"hi"`, TCP is free to deliver `"hel"`, then `"lohi"`. Or `"hellohi"` in one go. The kernel batches small writes together, splits big ones to fit network packets, and the receiver's read returns whatever has arrived so far. On your laptop, talking to localhost, the pieces often happen to line up, which is exactly why this bug survives testing and appears in production.

The same is true on the sending side: a single `send` may accept only part of your data when the kernel's buffer is full. Use the "send everything" call (`sendall`, `write_all`, Go's `Write`) unless you're handling partial writes yourself.

### Step 4: Framing puts the message boundaries back

Since the stream doesn't remember where your messages start and end, your protocol has to. That's called **framing**, and there are two common ways:

- **A delimiter.** End every message with a byte that can't appear inside one, usually a newline. Redis, SMTP and HTTP headers work like this. Easy to debug with `nc` or `telnet`, but the message can't contain the delimiter.
- **A length prefix.** Send the message's length first, as a fixed-size number, then exactly that many bytes. The message can contain anything, including binary data. HTTP bodies (`Content-Length`), PostgreSQL and most binary protocols work like this.

Either way, the receiver keeps a buffer: append whatever arrives, and pull complete messages off the front while there are any.

### Step 5: Closing is a message too

When the other side closes its write pipe, your read returns **end of stream**: zero bytes in Python and Rust, `io.EOF` in Go. That isn't an error; it's how "I'm done talking" is said. You can close just your own writing side (a **half-close**) and keep reading, which is how a client says "that's my whole request, now answer".

### Step 6: Without a timeout, a read can wait forever

If the other side crashes, loses power or simply stops answering, nothing tells your program. A read with no timeout blocks until the end of time. Every connect, read and write on a real network needs a time limit.

## Try it yourself

The sender writes three separate messages. The network chooses where each chunk ends: change the chunk sizes and watch what the receiver gets. Start with **no framing** and see the messages get glued together and torn apart. Then switch to **newline** or **length prefix** and see the same chunks produce the right messages every time.

{% include viz.html type="tcp-framing" %}

Notice that with framing, the receive buffer is doing the real work. A chunk can hold the end of one message and the start of the next; the buffer holds on to the leftover until the rest arrives.

## A line-based server and client

Here's a complete server that reads lines and answers each one in upper case, plus a client that talks to it. Both run in one program so you can try it without a second terminal. The server handles each connection on its own thread (a goroutine in Go), so a slow client doesn't block the others.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import socket
import threading


def handle(conn: socket.socket) -> None:
    # makefile gives a buffered reader, so each loop step is one whole line,
    # however the bytes were split on the way.
    with conn, conn.makefile("rb") as reader:
        for line in reader:
            conn.sendall(line.rstrip(b"\n").upper() + b"\n")


def serve(server: socket.socket) -> None:
    while True:
        try:
            conn, _addr = server.accept()
        except OSError:  # the listening socket was closed
            return
        threading.Thread(target=handle, args=(conn,), daemon=True).start()


def main() -> None:
    # Port 0 asks the OS for any free port.
    server = socket.create_server(("127.0.0.1", 0))
    port = server.getsockname()[1]
    threading.Thread(target=serve, args=(server,), daemon=True).start()

    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:
        reader = sock.makefile("rb")
        for word in ["hello", "hi", "goodbye"]:
            sock.sendall(word.encode() + b"\n")
            print(reader.readline().decode().rstrip("\n"))
    server.close()


if __name__ == "__main__":
    main()
# HELLO
# HI
# GOODBYE
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::io::{self, BufRead, BufReader, Write};
use std::net::{TcpListener, TcpStream};
use std::thread;
use std::time::Duration;

fn handle(stream: TcpStream) -> io::Result<()> {
    // One handle to write, a buffered one to read whole lines.
    let mut writer = stream.try_clone()?;
    let reader = BufReader::new(stream);
    for line in reader.lines() {
        let line = line?;
        writer.write_all(format!("{}\n", line.to_uppercase()).as_bytes())?;
    }
    Ok(())
}

fn main() -> io::Result<()> {
    // Port 0 asks the OS for any free port.
    let listener = TcpListener::bind("127.0.0.1:0")?;
    let addr = listener.local_addr()?;
    thread::spawn(move || {
        for stream in listener.incoming() {
            let Ok(stream) = stream else { continue };
            thread::spawn(move || {
                if let Err(e) = handle(stream) {
                    eprintln!("client error: {e}");
                }
            });
        }
    });

    let stream = TcpStream::connect_timeout(&addr, Duration::from_secs(5))?;
    stream.set_read_timeout(Some(Duration::from_secs(5)))?;
    let mut writer = stream.try_clone()?;
    let mut reader = BufReader::new(stream);
    for word in ["hello", "hi", "goodbye"] {
        writer.write_all(format!("{word}\n").as_bytes())?;
        let mut reply = String::new();
        reader.read_line(&mut reply)?;
        println!("{}", reply.trim_end());
    }
    Ok(())
}
// HELLO
// HI
// GOODBYE
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bufio"
	"fmt"
	"log"
	"net"
	"strings"
	"time"
)

func handle(conn net.Conn) {
	defer conn.Close()
	// Scanner splits the stream into lines, however the bytes arrived.
	sc := bufio.NewScanner(conn)
	for sc.Scan() {
		if _, err := fmt.Fprintf(conn, "%s\n", strings.ToUpper(sc.Text())); err != nil {
			return
		}
	}
}

func main() {
	// Port 0 asks the OS for any free port.
	ln, err := net.Listen("tcp", "127.0.0.1:0")
	if err != nil {
		log.Fatal(err)
	}
	defer ln.Close()
	go func() {
		for {
			conn, err := ln.Accept()
			if err != nil {
				return // listener closed
			}
			go handle(conn)
		}
	}()

	conn, err := net.DialTimeout("tcp", ln.Addr().String(), 5*time.Second)
	if err != nil {
		log.Fatal(err)
	}
	defer conn.Close()
	r := bufio.NewReader(conn)
	for _, word := range []string{"hello", "hi", "goodbye"} {
		conn.SetDeadline(time.Now().Add(5 * time.Second))
		fmt.Fprintf(conn, "%s\n", word)
		reply, err := r.ReadString('\n')
		if err != nil {
			log.Fatal(err)
		}
		fmt.Print(reply)
	}
}

// HELLO
// HI
// GOODBYE
```

</div>
</div>

The client creates its buffered reader **once** and keeps it for the whole connection. A buffered reader may have read past the end of the current line, so throwing it away and making a new one would lose those bytes.

## Length-prefixed messages

A newline protocol can't carry a message that contains a newline, or arbitrary binary data. A length prefix can. Each frame is a 4-byte length (big-endian, the usual "network byte order") followed by the payload.

The reader needs one helper the newline version didn't: **read exactly n bytes**, looping until they've all arrived. Rust and Go have it built in (`read_exact`, `io.ReadFull`); in Python you write the loop.

The reader also checks the length **before** allocating. Without that check, four bytes of garbage, or a hostile client, can make your server try to allocate 4 GB.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import socket
import struct
import threading

MAX_FRAME = 1 << 20  # refuse anything over 1 MiB


def recv_exact(sock: socket.socket, n: int) -> bytes | None:
    """Read exactly n bytes. None means the peer closed before sending any."""
    buf = bytearray()
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            if buf:
                raise ConnectionError("connection closed in the middle of a frame")
            return None
        buf += chunk
    return bytes(buf)


def send_frame(sock: socket.socket, payload: bytes) -> None:
    sock.sendall(struct.pack(">I", len(payload)) + payload)


def recv_frame(sock: socket.socket) -> bytes | None:
    header = recv_exact(sock, 4)
    if header is None:
        return None  # clean end of stream
    (length,) = struct.unpack(">I", header)
    if length > MAX_FRAME:
        raise ValueError(f"frame of {length} bytes is over the limit")
    body = recv_exact(sock, length)
    if body is None:
        raise ConnectionError("connection closed in the middle of a frame")
    return body


def handle(conn: socket.socket) -> None:
    with conn:
        try:
            while (frame := recv_frame(conn)) is not None:
                send_frame(conn, f"got {len(frame)} bytes".encode())
        except (ValueError, ConnectionError):
            return  # bad frame: drop the connection


def main() -> None:
    server = socket.create_server(("127.0.0.1", 0))
    port = server.getsockname()[1]

    def serve() -> None:
        while True:
            try:
                conn, _ = server.accept()
            except OSError:
                return
            threading.Thread(target=handle, args=(conn,), daemon=True).start()

    threading.Thread(target=serve, daemon=True).start()

    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:
        # Three frames in a single write: the server still sees three messages.
        payloads = [b"hello", b"two\nlines", b""]
        sock.sendall(b"".join(struct.pack(">I", len(p)) + p for p in payloads))
        for _ in payloads:
            print(recv_frame(sock).decode())

    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:
        sock.sendall(b"\xff\xff\xff\xff")  # claims a 4 GB frame
        if recv_frame(sock) is None:
            print("oversized frame: server closed the connection")
    server.close()


if __name__ == "__main__":
    main()
# got 5 bytes
# got 9 bytes
# got 0 bytes
# oversized frame: server closed the connection
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::io::{self, Read, Write};
use std::net::{TcpListener, TcpStream};
use std::thread;
use std::time::Duration;

const MAX_FRAME: u32 = 1 << 20; // refuse anything over 1 MiB

fn write_frame(w: &mut impl Write, payload: &[u8]) -> io::Result<()> {
    let len = u32::try_from(payload.len())
        .map_err(|_| io::Error::new(io::ErrorKind::InvalidInput, "payload too large"))?;
    w.write_all(&len.to_be_bytes())?;
    w.write_all(payload)
}

/// Ok(None) means the peer closed the connection between frames.
fn read_frame(r: &mut impl Read) -> io::Result<Option<Vec<u8>>> {
    let mut header = [0u8; 4];
    match r.read_exact(&mut header) {
        Ok(()) => {}
        Err(e) if e.kind() == io::ErrorKind::UnexpectedEof => return Ok(None),
        Err(e) => return Err(e),
    }
    let len = u32::from_be_bytes(header);
    if len > MAX_FRAME {
        let msg = format!("frame of {len} bytes is over the limit");
        return Err(io::Error::new(io::ErrorKind::InvalidData, msg));
    }
    let mut body = vec![0u8; len as usize];
    r.read_exact(&mut body)?;
    Ok(Some(body))
}

fn handle(mut stream: TcpStream) -> io::Result<()> {
    while let Some(frame) = read_frame(&mut stream)? {
        write_frame(&mut stream, format!("got {} bytes", frame.len()).as_bytes())?;
    }
    Ok(())
}

fn main() -> io::Result<()> {
    let listener = TcpListener::bind("127.0.0.1:0")?;
    let addr = listener.local_addr()?;
    thread::spawn(move || {
        for stream in listener.incoming().flatten() {
            // An error (like an oversized frame) ends this connection only.
            thread::spawn(move || handle(stream));
        }
    });

    let mut stream = TcpStream::connect(addr)?;
    stream.set_read_timeout(Some(Duration::from_secs(5)))?;
    // Three frames in a single write: the server still sees three messages.
    let payloads: [&[u8]; 3] = [b"hello", b"two\nlines", b""];
    let mut out = Vec::new();
    for p in payloads {
        write_frame(&mut out, p)?;
    }
    stream.write_all(&out)?;
    for _ in payloads {
        let reply = read_frame(&mut stream)?.expect("server closed early");
        println!("{}", String::from_utf8_lossy(&reply));
    }

    let mut stream = TcpStream::connect(addr)?;
    stream.set_read_timeout(Some(Duration::from_secs(5)))?;
    stream.write_all(&[0xff; 4])?; // claims a 4 GB frame
    if read_frame(&mut stream)?.is_none() {
        println!("oversized frame: server closed the connection");
    }
    Ok(())
}
// got 5 bytes
// got 9 bytes
// got 0 bytes
// oversized frame: server closed the connection
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bytes"
	"encoding/binary"
	"errors"
	"fmt"
	"io"
	"log"
	"net"
	"time"
)

const maxFrame = 1 << 20 // refuse anything over 1 MiB

func writeFrame(w io.Writer, payload []byte) error {
	var header [4]byte
	binary.BigEndian.PutUint32(header[:], uint32(len(payload)))
	if _, err := w.Write(header[:]); err != nil {
		return err
	}
	_, err := w.Write(payload)
	return err
}

// readFrame returns io.EOF when the peer closed the connection between frames.
func readFrame(r io.Reader) ([]byte, error) {
	var header [4]byte
	if _, err := io.ReadFull(r, header[:]); err != nil {
		return nil, err // io.EOF if nothing arrived, io.ErrUnexpectedEOF if part did
	}
	n := binary.BigEndian.Uint32(header[:])
	if n > maxFrame {
		return nil, fmt.Errorf("frame of %d bytes is over the limit", n)
	}
	body := make([]byte, n)
	if _, err := io.ReadFull(r, body); err != nil {
		return nil, err
	}
	return body, nil
}

func handle(conn net.Conn) {
	defer conn.Close()
	for {
		frame, err := readFrame(conn)
		if err != nil {
			return // EOF or a bad frame: either way, this connection is done
		}
		writeFrame(conn, []byte(fmt.Sprintf("got %d bytes", len(frame))))
	}
}

func main() {
	ln, err := net.Listen("tcp", "127.0.0.1:0")
	if err != nil {
		log.Fatal(err)
	}
	defer ln.Close()
	go func() {
		for {
			conn, err := ln.Accept()
			if err != nil {
				return
			}
			go handle(conn)
		}
	}()

	conn, err := net.Dial("tcp", ln.Addr().String())
	if err != nil {
		log.Fatal(err)
	}
	conn.SetDeadline(time.Now().Add(5 * time.Second))
	// Three frames in a single write: the server still sees three messages.
	payloads := [][]byte{[]byte("hello"), []byte("two\nlines"), {}}
	var out bytes.Buffer
	for _, p := range payloads {
		writeFrame(&out, p)
	}
	conn.Write(out.Bytes())
	for range payloads {
		reply, err := readFrame(conn)
		if err != nil {
			log.Fatal(err)
		}
		fmt.Println(string(reply))
	}
	conn.Close()

	conn, err = net.Dial("tcp", ln.Addr().String())
	if err != nil {
		log.Fatal(err)
	}
	defer conn.Close()
	conn.SetDeadline(time.Now().Add(5 * time.Second))
	conn.Write([]byte{0xff, 0xff, 0xff, 0xff}) // claims a 4 GB frame
	if _, err := readFrame(conn); errors.Is(err, io.EOF) {
		fmt.Println("oversized frame: server closed the connection")
	}
}

// got 5 bytes
// got 9 bytes
// got 0 bytes
// oversized frame: server closed the connection
```

</div>
</div>

The client builds all three frames in memory and sends them with **one** write. That's not just for the demonstration: writing a 4-byte header and then the body as two small writes can stall for tens of milliseconds, because of how Nagle's algorithm and delayed acknowledgements interact. Build the frame first, use a buffered writer, or turn on `TCP_NODELAY`.

## Timeouts and closing

Two more things every real client needs. First, a time limit on reads, so a server that stops answering can't freeze you. Second, a way to say "I've sent everything" without closing the connection before the answer comes back: the half-close.

This program starts two servers. One accepts and never answers; the client gives up after 200 ms. The other reads until the client half-closes, then replies with how much it read.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import socket
import threading
from collections.abc import Callable


def start_server(handle: Callable[[socket.socket], None]) -> int:
    server = socket.create_server(("127.0.0.1", 0))

    def serve() -> None:
        while True:
            conn, _ = server.accept()
            threading.Thread(target=handle, args=(conn,), daemon=True).start()

    threading.Thread(target=serve, daemon=True).start()
    return server.getsockname()[1]


def silent(conn: socket.socket) -> None:
    with conn:
        conn.recv(1)  # wait for the client to go away, never answer


def count_until_eof(conn: socket.socket) -> None:
    with conn:
        total = 0
        while chunk := conn.recv(4096):  # b"" means the client stopped writing
            total += len(chunk)
        conn.sendall(f"read {total} bytes".encode())


def main() -> None:
    port = start_server(silent)
    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:
        sock.settimeout(0.2)
        try:
            sock.recv(1024)
        except TimeoutError:
            print("no reply within 0.2 s: giving up")

    port = start_server(count_until_eof)
    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:
        sock.sendall(b"x" * 10_000)
        sock.shutdown(socket.SHUT_WR)  # half-close: done writing, still reading
        reply = b""
        while chunk := sock.recv(4096):
            reply += chunk
        print(reply.decode())


if __name__ == "__main__":
    main()
# no reply within 0.2 s: giving up
# read 10000 bytes
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::io::{self, Read, Write};
use std::net::{Shutdown, SocketAddr, TcpListener, TcpStream};
use std::thread;
use std::time::Duration;

fn start_server(handle: fn(TcpStream)) -> io::Result<SocketAddr> {
    let listener = TcpListener::bind("127.0.0.1:0")?;
    let addr = listener.local_addr()?;
    thread::spawn(move || {
        for stream in listener.incoming().flatten() {
            thread::spawn(move || handle(stream));
        }
    });
    Ok(addr)
}

fn silent(mut stream: TcpStream) {
    let _ = stream.read(&mut [0u8; 1]); // wait for the client to go away
}

fn count_until_eof(mut stream: TcpStream) {
    let mut data = Vec::new();
    // read_to_end returns once the client stops writing.
    if stream.read_to_end(&mut data).is_ok() {
        let _ = stream.write_all(format!("read {} bytes", data.len()).as_bytes());
    }
}

fn main() -> io::Result<()> {
    let addr = start_server(silent)?;
    let mut stream = TcpStream::connect_timeout(&addr, Duration::from_secs(5))?;
    stream.set_read_timeout(Some(Duration::from_millis(200)))?;
    match stream.read(&mut [0u8; 1024]) {
        // Unix reports a timeout as WouldBlock, Windows as TimedOut.
        Err(e) if matches!(e.kind(), io::ErrorKind::WouldBlock | io::ErrorKind::TimedOut) => {
            println!("no reply within 0.2 s: giving up");
        }
        other => println!("unexpected: {other:?}"),
    }

    let addr = start_server(count_until_eof)?;
    let mut stream = TcpStream::connect_timeout(&addr, Duration::from_secs(5))?;
    stream.set_read_timeout(Some(Duration::from_secs(5)))?;
    stream.write_all(&[b'x'; 10_000])?;
    stream.shutdown(Shutdown::Write)?; // half-close: done writing, still reading
    let mut reply = String::new();
    stream.read_to_string(&mut reply)?;
    println!("{reply}");
    Ok(())
}
// no reply within 0.2 s: giving up
// read 10000 bytes
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bytes"
	"errors"
	"fmt"
	"io"
	"log"
	"net"
	"os"
	"time"
)

func startServer(handle func(net.Conn)) string {
	ln, err := net.Listen("tcp", "127.0.0.1:0")
	if err != nil {
		log.Fatal(err)
	}
	go func() {
		for {
			conn, err := ln.Accept()
			if err != nil {
				return
			}
			go handle(conn)
		}
	}()
	return ln.Addr().String()
}

func silent(conn net.Conn) {
	defer conn.Close()
	conn.Read(make([]byte, 1)) // wait for the client to go away
}

func countUntilEOF(conn net.Conn) {
	defer conn.Close()
	data, err := io.ReadAll(conn) // returns once the client stops writing
	if err == nil {
		fmt.Fprintf(conn, "read %d bytes", len(data))
	}
}

func main() {
	conn, err := net.DialTimeout("tcp", startServer(silent), 5*time.Second)
	if err != nil {
		log.Fatal(err)
	}
	conn.SetReadDeadline(time.Now().Add(200 * time.Millisecond))
	if _, err := conn.Read(make([]byte, 1024)); errors.Is(err, os.ErrDeadlineExceeded) {
		fmt.Println("no reply within 0.2 s: giving up")
	}
	conn.Close()

	conn, err = net.DialTimeout("tcp", startServer(countUntilEOF), 5*time.Second)
	if err != nil {
		log.Fatal(err)
	}
	defer conn.Close()
	conn.SetDeadline(time.Now().Add(5 * time.Second))
	conn.Write(bytes.Repeat([]byte("x"), 10_000))
	conn.(*net.TCPConn).CloseWrite() // half-close: done writing, still reading
	reply, err := io.ReadAll(conn)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(string(reply))
}

// no reply within 0.2 s: giving up
// read 10000 bytes
```

</div>
</div>

A timeout and an end of stream look similar (no data) but mean opposite things. A timeout says "nothing yet; the connection may still be fine". An end of stream says "the other side has finished writing and nothing more will ever come". Treat them differently: retry or give up on a timeout, finish up on end of stream.

## How the three compare

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Listen | `socket.create_server(addr)` | `TcpListener::bind(addr)` | `net.Listen("tcp", addr)` |
| Accept | `server.accept()` | `listener.accept()` or `incoming()` | `ln.Accept()` |
| Connect with a timeout | `socket.create_connection(addr, timeout=s)` | `TcpStream::connect_timeout` | `net.DialTimeout` |
| Read timeout | `sock.settimeout(s)`: a duration | `set_read_timeout(Some(d))`: a duration | `SetReadDeadline(t)`: a point in time |
| Send everything | `sendall` (not `send`) | `write_all` (not `write`) | `Write` always writes it all or errors |
| Read exactly n bytes | Your own loop over `recv` | `read_exact` | `io.ReadFull` |
| Read a line | `sock.makefile("rb").readline()` | `BufReader::read_line` | `bufio.Reader.ReadString('\n')` |
| End of stream | `recv` returns `b""` | `read` returns `Ok(0)` | `io.EOF` |
| Half-close | `sock.shutdown(socket.SHUT_WR)` | `shutdown(Shutdown::Write)` | `conn.(*net.TCPConn).CloseWrite()` |
| Nagle's algorithm | On | On (`set_nodelay(true)` to turn off) | Off by default |
| Many clients | Thread per connection, or `asyncio` | Thread per connection, or Tokio | Goroutine per connection |

## Mistakes that bite

- **Treating one read as one message.** It works on localhost and fails under load or across the internet. Always frame, always buffer.
- **Using `send` instead of `sendall` in Python** (or `write` instead of `write_all` in Rust). Both may send only part of the data and tell you how much; ignoring the return value silently drops the rest.
- **Spinning on end of stream.** In Python and Rust, a read that returns zero bytes means the peer closed. A loop that doesn't check for it spins at 100% CPU forever.
- **No timeouts.** A peer that vanishes without closing (crash, unplugged cable, NAT box forgets you) leaves your read blocked indefinitely. Set a connect timeout and a read timeout on every client connection. Servers need them too, or a slow client can hold a thread forever (the "slowloris" attack).
- **Setting a Go deadline once.** Deadlines are absolute times, not durations. `SetReadDeadline(time.Now().Add(5 * time.Second))` at the start of a long connection means every read fails after five seconds, even while data is flowing. Reset it before each read, or before each request.
- **Trusting the length prefix.** Check it against a limit before allocating, or one bad frame takes the whole server down.
- **Recreating a buffered reader.** A buffered reader reads ahead. Wrap the connection once and keep using the same reader, or bytes go missing between messages.
- **Small writes in a row.** A header write followed by a body write can add 40 ms of latency in Python and Rust because of Nagle's algorithm. Assemble the frame first or use a buffered writer.
- **Binding to `0.0.0.0` by accident.** That exposes the service to the whole network. For local tools and tests, bind to `127.0.0.1`.
- **"Address already in use" after a restart.** Closed connections linger in the `TIME_WAIT` state for a minute or so. Go, Rust and Python's `create_server` set `SO_REUSEADDR` for you; a hand-built Python `socket.socket()` server doesn't, so set it before `bind`.
- **Closing with unread data.** If you close a connection while the peer's data is still sitting unread in your receive buffer, the OS sends a reset instead of a clean close, and the peer may lose your last reply. Read until the request is complete before closing.
- **Sending plain TCP over the internet.** Anyone on the path can read and alter it. Wrap it in TLS (`ssl` in Python, `rustls` in Rust, `crypto/tls` in Go), or use a protocol that already does.

## Choosing to use raw TCP

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Write your own TCP protocol when

- You're implementing an existing protocol (Redis, SMTP, a game server, a device on the network) that is defined on top of TCP.
- You need low, predictable latency on long-lived connections, and HTTP's per-request overhead matters.
- Both ends are yours, and the messages are simple enough to frame with newlines or a length prefix.

</div>
<div class="verdict-no" markdown="1">
### Reach for something higher-level when

- You're talking to a web service: use an [HTTP client](/languages/http-client/), which already handles framing, timeouts, retries and TLS.
- You need request/response with typed messages between services: gRPC or HTTP with JSON gives you framing, errors and tooling for free.
- You need delivery even when the other side is offline: a message queue (Kafka, RabbitMQ, NATS) stores messages for you.
- You're sending small, independent messages where a lost one doesn't matter (live telemetry, game state): UDP avoids TCP's head-of-line blocking.
- You need thousands of connections in one process: use an async runtime ([async IO](/languages/general/async-io/)) rather than a thread per connection.

</div>
</div>

## Check yourself

<details class="check">
<summary>A client calls send("abc") and then send("def"). What can the server's first recv(1024) return?</summary>
<p>Any non-empty prefix of "abcdef": "a", "abc", "abcd", "abcdef" and so on. TCP guarantees the order of the bytes, not where the reads split them. It will never return "def" before "abc".</p>
</details>

<details class="check">
<summary>Why does a length-prefixed reader need a "read exactly n bytes" helper?</summary>
<p>Because a single read can return fewer bytes than asked for, even when more are on the way. The helper keeps reading until all n bytes are in, or the connection closes partway, which is an error.</p>
</details>

<details class="check">
<summary>A read returns zero bytes (Python, Rust) or io.EOF (Go). Did it time out?</summary>
<p>No. It means the peer has closed its writing side, and nothing more will arrive. A timeout shows up as an error instead: TimeoutError in Python, WouldBlock or TimedOut in Rust, os.ErrDeadlineExceeded in Go.</p>
</details>

<details class="check">
<summary>A client sends a request, then closes the connection to show the request is complete. It never gets the answer. What should it do instead?</summary>
<p>Half-close: shut down only its writing side. The server sees end of stream, knows the request is complete, and can still send the answer back on the other direction of the connection.</p>
</details>

<details class="check">
<summary>Why choose a length prefix over newline framing for a file-transfer protocol?</summary>
<p>A file can contain any byte, including newlines, so a delimiter can't mark where it ends without escaping. A length prefix says up front how many bytes to read, so the content can be anything. It also lets the receiver check the size against a limit before reading.</p>
</details>
