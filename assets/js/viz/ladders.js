// The conversations message-ladder.js can draw. A step is either a message
// { from, to, text, say } or something one machine does { at, text, say }.
// Optional: lost, state, dashed, ms (a clock reading), set (new text under a
// machine). Times come from the lab, where web is 24 ms away.

const LW = ["laptop", "web"];

export const LADDERS = {
  /* TCP -------------------------------------------------------------- */
  tcp: {
    group: "tcp", label: "Opening a connection", time: true, actors: LW,
    intro: "The laptop wants to talk to port 80 on web. Neither side has any record of the other yet.",
    steps: [
      { from: "laptop", to: "web", text: "SYN, seq 1000", ms: 0, set: { laptop: "SYN-SENT", web: "LISTEN" }, say: "SYN: \"I want to talk, and I will number my bytes from 1000.\" The laptop now waits, in the state SYN-SENT." },
      { from: "web", to: "laptop", text: "SYN-ACK, seq 5000, ack 1001", ms: 12, set: { web: "SYN-RECV" }, say: "web answers two things in one packet: \"I heard you, your next byte should be 1001\" and \"I will number mine from 5000\"." },
      { at: "laptop", text: "connected", ms: 24, set: { laptop: "ESTABLISHED" }, state: "done", say: "One round trip after it started, the laptop knows that both directions work. Its program's connect() call returns here." },
      { from: "laptop", to: "web", text: "ACK, ack 5001", ms: 24, say: "The laptop confirms web's numbering. Without this third message, web would not know that its own SYN arrived." },
      { at: "web", text: "connected", ms: 36, set: { web: "ESTABLISHED" }, state: "done", say: "Now web knows it as well, and its program is handed the connection. Whether this last packet has arrived, the laptop learns only from web's next answer." },
      { from: "laptop", to: "web", text: "GET / (81 bytes, seq 1001)", ms: 25, say: "The laptop did not wait before sending data. Its request is right behind the ACK." },
    ],
    end: "Three messages, one round trip of waiting. Every new TCP connection pays this price before the first useful byte.",
  },
  tcprefused: {
    group: "tcp", label: "Nothing is listening", time: true, actors: LW,
    intro: "The laptop tries port 25. The machine is up, but no program there is listening on 25.",
    steps: [
      { from: "laptop", to: "web", text: "SYN to port 25", ms: 0, set: { laptop: "SYN-SENT" }, say: "The same opening message, to a port with nobody behind it." },
      { from: "web", to: "laptop", text: "RST", ms: 12, state: "warn", say: "web's operating system answers for the missing program: RST, reset. \"There is nothing here. Go away.\"" },
      { at: "laptop", text: "Connection refused", ms: 24, state: "warn", set: { laptop: "CLOSED" }, say: "The error arrives after one round trip. It is fast, and it is good news of a kind: the network works both ways and the machine is alive." },
    ],
  },
  tcpsilent: {
    group: "tcp", label: "A firewall drops it", time: true, actors: ["laptop", "firewall", "web"],
    intro: "This time a firewall between the two throws the packet away without a word.",
    steps: [
      { from: "laptop", to: "firewall", text: "SYN", ms: 0, set: { laptop: "SYN-SENT" }, say: "The opening message leaves as usual." },
      { at: "firewall", text: "dropped", ms: 2, state: "warn", say: "The rule says drop. web never sees it, and the laptop is not told." },
      { from: "laptop", to: "firewall", text: "SYN again", ms: 1000, say: "After about a second with no answer, the laptop assumes the packet was lost and tries again." },
      { from: "laptop", to: "firewall", text: "SYN again", ms: 2000, say: "And again. Linux knocks once per second at first, five times. (Versions before 6.5 double the wait from the start.)" },
      { from: "laptop", to: "firewall", text: "SYN again", ms: 7000, say: "From then on it doubles the wait each time: 2 seconds, 4, 8, and so on. To its user, the program looks frozen." },
      { at: "laptop", text: "Connection timed out", ms: 135000, state: "warn", set: { laptop: "CLOSED" }, say: "Linux gives up after a little more than two minutes by default. Remember the difference: refused is instant and means a machine said no. A timeout is slow and means nobody said anything." },
    ],
  },
  tcpclose: {
    group: "tcp", label: "Closing politely", time: true, actors: LW,
    intro: "The laptop has everything it wanted. Each direction is closed separately, because one side may still have things to say.",
    steps: [
      { from: "laptop", to: "web", text: "FIN", ms: 0, set: { laptop: "FIN-WAIT-1", web: "ESTABLISHED" }, say: "FIN: \"I have nothing more to send.\" The laptop can still receive." },
      { from: "web", to: "laptop", text: "ACK", ms: 12, set: { web: "CLOSE-WAIT" }, say: "web's operating system confirms at once and tells the program. Until the program closes its side, web sits in CLOSE-WAIT." },
      { at: "laptop", text: "waiting for web's FIN", ms: 24, set: { laptop: "FIN-WAIT-2" }, say: "Half of the connection is closed. A pile of CLOSE-WAIT entries on a server means a program that forgets to do the next step." },
      { from: "web", to: "laptop", text: "FIN", ms: 26, set: { web: "LAST-ACK" }, say: "web's program closes too. Often this rides in the same packet as the ACK above, when the program has nothing more to say." },
      { from: "laptop", to: "web", text: "ACK", ms: 38, set: { laptop: "TIME-WAIT", web: "CLOSED" }, say: "The laptop confirms, and web can forget everything." },
      { at: "laptop", text: "TIME-WAIT, 60 seconds", ms: 38, state: "new", say: "The side that closed first keeps a note for a minute (on Linux), in case its last ACK was lost or an old packet turns up late. It costs almost nothing and is normal." },
    ],
  },
  tcplost: {
    group: "tcp", label: "One packet goes missing", time: true, actors: LW,
    intro: "web is sending a file in pieces of 1000 bytes. Watch what happens when the second one is lost.",
    steps: [
      { from: "web", to: "laptop", text: "bytes 1 to 1000", ms: 0, say: "The first piece arrives." },
      { from: "web", to: "laptop", text: "bytes 1001 to 2000", ms: 1, lost: true, say: "The second is lost somewhere. Nobody notices yet." },
      { from: "web", to: "laptop", text: "bytes 2001 to 3000", ms: 2, say: "The third arrives. The laptop has a hole." },
      { from: "laptop", to: "web", text: "ACK 1001, but I have 2001-3000", ms: 14, say: "\"The next byte I need is 1001.\" It adds what it did receive (SACK), so web will not resend that." },
      { from: "web", to: "laptop", text: "bytes 3001 to 4000", ms: 3, say: "More pieces keep arriving." },
      { from: "laptop", to: "web", text: "ACK 1001, have 2001-4000", ms: 15, say: "The same number again: a duplicate acknowledgement. Something is missing, and data is still flowing." },
      { from: "web", to: "laptop", text: "bytes 4001 to 5000", ms: 4, say: "And another." },
      { from: "laptop", to: "web", text: "ACK 1001, have 2001-5000", ms: 16, say: "The third duplicate. That is the signal that web was waiting for." },
      { from: "web", to: "laptop", text: "bytes 1001 to 2000", ms: 28, state: "new", say: "Fast retransmit: web sends the missing piece again without waiting for a timer." },
      { from: "laptop", to: "web", text: "ACK 5001", ms: 40, state: "done", say: "The hole is filled, and one ACK covers everything. The program on the laptop receives all the bytes in order and never knows." },
    ],
  },
  /* Kept connections ------------------------------------------------- */
  reusenew: {
    group: "reuse", label: "A new connection for each question", time: true, actors: ["program", "shop"],
    intro: "The shop is 24 ms away and there is always somebody in it. The program wants soup, twice.",
    steps: [
      { from: "program", to: "shop", text: "SYN", ms: 0, say: "First the handshake." },
      { from: "shop", to: "program", text: "SYN-ACK", ms: 12, say: "One round trip, and no question has been asked yet." },
      { from: "program", to: "shop", text: "soup, please", ms: 24, say: "Now the question can leave." },
      { from: "shop", to: "program", text: "soup", ms: 36, say: "It is there at 48 ms." },
      { from: "program", to: "shop", text: "FIN", ms: 48, say: "The program closes the connection, and throws away what it has just paid for." },
      { from: "program", to: "shop", text: "SYN", ms: 49, say: "One moment later it wants a second soup. Everything from the beginning." },
      { from: "shop", to: "program", text: "SYN-ACK", ms: 61, say: "The same round trip a second time." },
      { from: "program", to: "shop", text: "soup, please", ms: 73, say: "The second question." },
      { from: "shop", to: "program", text: "soup", ms: 85, state: "done", say: "The second soup is there at 97 ms." },
    ],
    end: "Four round trips for two questions. With encryption, it would be six.",
  },
  reusekept: {
    group: "reuse", label: "One connection from the shelf", time: true, actors: ["program", "shop"],
    intro: "The same two soups. This time the program does not close the connection after the first one.",
    steps: [
      { from: "program", to: "shop", text: "SYN", ms: 0, say: "The first question pays the full price." },
      { from: "shop", to: "program", text: "SYN-ACK", ms: 12, say: "One round trip." },
      { from: "program", to: "shop", text: "soup, please", ms: 24, say: "The question." },
      { from: "shop", to: "program", text: "soup", ms: 36, say: "The answer is there at 48 ms." },
      { at: "program", text: "onto the shelf", ms: 48, state: "new", say: "The program puts the connection aside, with a note of the time." },
      { from: "program", to: "shop", text: "soup, please", ms: 49, say: "The next question takes it down again, and leaves at once." },
      { from: "shop", to: "program", text: "soup", ms: 61, state: "done", say: "The second soup is there at 73 ms, after one round trip. It can't be faster over this distance." },
    ],
  },
  reusestale: {
    group: "reuse", label: "The shop has hung up", time: true, actors: ["program", "its system", "shop"],
    intro: "The connection lies on the shelf. The shop has a patience of 5 seconds, and nobody has told the program. Its operating system is drawn as a machine of its own here.",
    steps: [
      { from: "shop", to: "its system", text: "FIN", ms: 5000, set: { "its system": "CLOSE-WAIT", shop: "FIN-WAIT-2" }, say: "Five silent seconds are over. The shop says goodbye." },
      { from: "its system", to: "shop", text: "ACK", ms: 5012, say: "The operating system confirms it and makes a note: CLOSE-WAIT. It does not wake the program, because the program has not asked." },
      { at: "program", text: "resting", ms: 6000, say: "The connection is still on the shelf, and looks as good as new." },
      { from: "program", to: "its system", text: "soup, please", ms: 8000, say: "Eight seconds after the last question, the program takes it down and sends." },
      { from: "its system", to: "shop", text: "soup, please", ms: 8000, say: "The question leaves, to somebody who has gone." },
      { from: "its system", to: "program", text: "the other side has hung up", ms: 8001, state: "warn", say: "The program reads, and gets the goodbye that has been waiting for three seconds. An error after one millisecond." },
      { from: "shop", to: "its system", text: "RST", ms: 8012, state: "warn", set: { shop: "CLOSED", "its system": "CLOSED" }, say: "Then comes the shop's reply to the question: there is nobody here any more." },
    ],
    end: "Fast failure after a pause, and success on the second try. The cure: rest for less time than the shop waits.",
  },
  reuseforgot: {
    group: "reuse", label: "The firewall has forgotten", time: true, actors: ["program", "firewall", "shop"],
    intro: "The shop has endless patience. But a firewall on the way deletes everything that has been silent for five seconds.",
    steps: [
      { from: "program", to: "firewall", text: "soup, please", ms: 0, set: { program: "ESTAB", firewall: "1 note", shop: "ESTAB" }, say: "The firewall knows this conversation and lets it through." },
      { from: "firewall", to: "shop", text: "soup, please", ms: 2, say: "The shop gets the question." },
      { from: "shop", to: "program", text: "soup", ms: 12, say: "And answers. Then there is silence." },
      { at: "firewall", text: "note deleted", ms: 5024, state: "warn", set: { firewall: "0 notes" }, say: "After five seconds the firewall tidies up. It sends no message to anybody." },
      { from: "program", to: "firewall", text: "soup, please", ms: 8000, lost: true, say: "The next question. For the firewall it is the middle of a conversation that it has never heard of. Dropped." },
      { from: "program", to: "firewall", text: "soup, please", ms: 8230, lost: true, say: "TCP repeats it. In vain." },
      { from: "program", to: "firewall", text: "soup, please", ms: 8700, lost: true, say: "And again, with longer and longer pauses." },
      { at: "program", text: "timed out", ms: 18000, state: "warn", say: "After ten seconds, the program loses its patience. Both ends still say ESTAB. Nobody has been told anything, and that is the sign of this fault." },
    ],
    end: "Slow failure after a pause. The cure: a sign of life more often than the firewall forgets.",
  },
  reusenagle: {
    group: "reuse", label: "Two small pieces", time: true, actors: ["program's TCP", "shop's TCP", "shop"],
    intro: "The two machines stand next to each other, half a millisecond apart. The program sends its question in two pieces: a name, and an empty line.",
    steps: [
      { from: "program's TCP", to: "shop's TCP", text: "\"ann\"", ms: 0, say: "The first piece leaves at once. Nothing else is on its way." },
      { at: "program's TCP", text: "holds it back", ms: 0, state: "warn", say: "The second piece is ready. But it is small, and the first one is not confirmed yet. Nagle's rule: wait and collect." },
      { from: "shop's TCP", to: "shop", text: "\"ann\"", ms: 0, say: "The shop gets a name. Without the empty line the question is not complete, so it says nothing and goes on reading." },
      { at: "shop's TCP", text: "waits, too", ms: 1, state: "warn", say: "Perhaps the shop will answer in a moment. Then the confirmation could travel with it. So it waits, too." },
      { from: "shop's TCP", to: "program's TCP", text: "ACK", ms: 41, say: "After 40 ms, it gives up waiting and sends a bare confirmation." },
      { from: "program's TCP", to: "shop's TCP", text: "the empty line", ms: 41, say: "At last nothing is on its way any more. The second piece may leave." },
      { from: "shop's TCP", to: "shop", text: "the question is complete", ms: 42, say: "The shop answers within a millisecond." },
      { from: "shop", to: "program's TCP", text: "soup for ann", ms: 42, state: "done", say: "43 ms for a question that needs one. Both sides have followed a sensible rule." },
    ],
    end: "The cure: send what belongs together in one piece.",
  },
  /* QUIC ------------------------------------------------------------- */
  tcptls: {
    group: "quic", label: "TCP, then TLS 1.3, then a request", time: true, actors: LW,
    intro: "The classic way to fetch a page over HTTPS. Count the round trips before the first useful byte.",
    steps: [
      { from: "laptop", to: "web", text: "TCP SYN", ms: 0, say: "First the connection." },
      { from: "web", to: "laptop", text: "TCP SYN-ACK", ms: 12, say: "One round trip gone." },
      { from: "laptop", to: "web", text: "TLS ClientHello", ms: 24, say: "Then the encryption: which ciphers, and half of a key exchange." },
      { from: "web", to: "laptop", text: "ServerHello, certificate, Finished", ms: 36, say: "Second round trip gone." },
      { from: "laptop", to: "web", text: "Finished + GET /", ms: 48, say: "Only now can the request leave." },
      { from: "web", to: "laptop", text: "200 OK", ms: 60, state: "done", say: "The answer lands at 72 ms: three round trips of 24." },
    ],
  },
  quic: {
    group: "quic", label: "QUIC: both at once", time: true, actors: LW,
    intro: "QUIC opens the connection and sets up encryption in the same messages.",
    steps: [
      { from: "laptop", to: "web", text: "Initial: ClientHello", ms: 0, say: "One UDP packet carries the connection request and the TLS hello together." },
      { from: "web", to: "laptop", text: "Initial + Handshake: certificate", ms: 12, say: "web answers both. One round trip." },
      { from: "laptop", to: "web", text: "Finished + GET /", ms: 24, say: "The request leaves after one round trip instead of two." },
      { from: "web", to: "laptop", text: "200 OK", ms: 36, state: "done", say: "The answer lands at 48 ms. One whole round trip was saved." },
    ],
  },
  quic0: {
    group: "quic", label: "QUIC: coming back (0-RTT)", time: true, actors: LW,
    intro: "The laptop has talked to web before and kept a ticket.",
    steps: [
      { from: "laptop", to: "web", text: "ClientHello + ticket + GET /", ms: 0, say: "The request rides in the very first packet, encrypted with a key from last time." },
      { from: "web", to: "laptop", text: "handshake + 200 OK", ms: 12, state: "done", say: "The answer lands at 24 ms, one round trip after the start. The catch: an attacker who recorded that first packet can send it again, so servers accept only harmless requests this way." },
    ],
  },
  /* DHCP ------------------------------------------------------------- */
  dhcp: {
    group: "dhcp", label: "A new device gets an address", actors: [{ id: "phone", label: "phone" }, { id: "gw", label: "gw (DHCP)" }],
    intro: "The phone has just joined. It has no address, and does not know who to ask.",
    steps: [
      { from: "phone", to: "gw", text: "DISCOVER, to everyone", set: { phone: "0.0.0.0" }, say: "It shouts to the whole network: \"is there a DHCP server?\" The packet is from 0.0.0.0 to 255.255.255.255, because it knows nothing else." },
      { from: "gw", to: "phone", text: "OFFER 192.168.10.136", say: "The server picks a free address and offers it, with the subnet mask, the router and the DNS server. Nothing is agreed yet." },
      { from: "phone", to: "gw", text: "REQUEST 192.168.10.136, to everyone", say: "\"I will take that one.\" It is broadcast so that any other server that made an offer knows it was not chosen." },
      { from: "gw", to: "phone", text: "ACK, yours for 1 hour", state: "done", set: { phone: "192.168.10.136" }, say: "Agreed. This is a lease, not a gift: it runs out." },
      { at: "phone", text: "at 30 minutes: renew", say: "Half way through the lease the phone asks to extend it, and this time it talks to the server directly." },
      { from: "phone", to: "gw", text: "REQUEST (renew)", say: "One question." },
      { from: "gw", to: "phone", text: "ACK, another hour", state: "done", say: "One answer. A device that stays never notices." },
    ],
    end: "Discover, Offer, Request, Acknowledge. People remember it as DORA.",
  },
  dhcpnone: {
    group: "dhcp", label: "No server answers", actors: [{ id: "phone", label: "phone" }, { id: "gw", label: "gw (DHCP is off)" }],
    intro: "The same phone, but the DHCP service has stopped.",
    steps: [
      { from: "phone", to: "gw", text: "DISCOVER", set: { phone: "0.0.0.0" }, say: "Is anyone there?" },
      { from: "phone", to: "gw", text: "DISCOVER", say: "It asks again, waiting longer each time." },
      { from: "phone", to: "gw", text: "DISCOVER", say: "Still nothing." },
      { at: "phone", text: "169.254.87.12", state: "warn", set: { phone: "169.254.87.12" }, say: "Many systems now invent an address in 169.254.0.0/16 for themselves. When you see 169.254, read it as \"DHCP failed\". It works only for talking to neighbours who did the same." },
    ],
  },
  /* DNS -------------------------------------------------------------- */
  dns: {
    group: "dns", label: "A name nobody has asked for yet", actors: ["laptop", "resolver", "root", "example", "harbor"],
    intro: "The laptop asks its resolver for www.harbor.example. The resolver's memory is empty.",
    steps: [
      { from: "laptop", to: "resolver", text: "www.harbor.example?", say: "The laptop asks one question and expects a finished answer. All the walking is done by the resolver." },
      { from: "resolver", to: "root", text: "www.harbor.example?", say: "The resolver knows only one thing by heart: the addresses of the root servers." },
      { from: "root", to: "resolver", text: "ask example's servers", say: "The root does not know the answer. It knows who runs .example. This is a referral." },
      { from: "resolver", to: "example", text: "www.harbor.example?", say: "The same question, one level down." },
      { from: "example", to: "resolver", text: "ask harbor's servers", say: "The registry does not know either. It knows who runs harbor.example." },
      { from: "resolver", to: "harbor", text: "www.harbor.example?", say: "Third time." },
      { from: "harbor", to: "resolver", text: "192.0.2.80, keep 300 s", state: "done", say: "This server is the authority: its answer is the truth, not a copy. 300 seconds is how long it may be remembered." },
      { from: "resolver", to: "laptop", text: "192.0.2.80", state: "done", say: "The laptop gets its answer. The resolver keeps everything that it learned, including who runs .example." },
    ],
  },
  dnscached: {
    group: "dns", label: "The same name a minute later", actors: ["laptop", "resolver", "root", "example", "harbor"],
    intro: "Another machine asks for the same name 60 seconds later.",
    steps: [
      { from: "laptop", to: "resolver", text: "www.harbor.example?", say: "The same question." },
      { at: "resolver", text: "in memory, 240 s left", say: "The resolver still has it. Of the 300 seconds, 240 remain." },
      { from: "resolver", to: "laptop", text: "192.0.2.80, 240 s", state: "done", say: "The answer comes straight back. This is why DNS is fast in practice, and also why a change takes time to reach everybody." },
    ],
  },
  dnssibling: {
    group: "dns", label: "A neighbouring name", actors: ["laptop", "resolver", "root", "example", "harbor"],
    intro: "Now somebody asks for mail.harbor.example, which nobody has asked for before.",
    steps: [
      { from: "laptop", to: "resolver", text: "mail.harbor.example?", say: "A new name, so the answer is not in memory." },
      { from: "resolver", to: "harbor", text: "mail.harbor.example?", say: "But the resolver remembers who runs harbor.example, so it skips the root and the registry." },
      { from: "harbor", to: "resolver", text: "192.0.2.80", state: "done", say: "One question instead of three." },
      { from: "resolver", to: "laptop", text: "192.0.2.80", state: "done", say: "This is why the root servers are not crushed: almost nobody needs to ask them." },
    ],
  },
  dnsnx: {
    group: "dns", label: "A name that does not exist", actors: ["laptop", "resolver", "root", "example", "harbor"],
    intro: "Someone types wwww.harbor.example by mistake.",
    steps: [
      { from: "laptop", to: "resolver", text: "wwww.harbor.example?", say: "One w too many." },
      { from: "resolver", to: "harbor", text: "wwww.harbor.example?", say: "The resolver asks the authority." },
      { from: "harbor", to: "resolver", text: "NXDOMAIN", state: "warn", say: "NXDOMAIN: \"I am in charge of this domain, and there is no such name\". That is a definite answer, not a failure." },
      { from: "resolver", to: "laptop", text: "NXDOMAIN", state: "warn", say: "The \"no\" is remembered too, here for 60 seconds. The owner of harbor.example has set this time, in the SOA record of the zone. If you create the name now, people who asked a moment ago keep hearing no until it is over." },
    ],
  },
  /* TLS -------------------------------------------------------------- */
  tls: {
    group: "tls", label: "A TLS 1.3 handshake", actors: LW,
    intro: "A TCP connection is open. Everything on it can still be read by anyone on the path.",
    steps: [
      { from: "laptop", to: "web", text: "ClientHello: www.harbor.example?", say: "The laptop lists the ciphers it knows, sends its half of a key exchange, and names the site it wants (SNI). This message is readable by everyone." },
      { from: "web", to: "laptop", text: "ServerHello: my half", say: "web picks a cipher and sends its own half. Each side can now work out the same secret. Someone who saw both halves cannot." },
      { at: "web", text: "encryption on", state: "done", say: "From here on, every message is encrypted." },
      { from: "web", to: "laptop", text: "Certificate", say: "\"I am www.harbor.example, and this authority vouches for my public key.\"" },
      { from: "web", to: "laptop", text: "CertificateVerify, Finished", say: "A certificate is public, so showing one proves nothing. web also signs this conversation with its private key, which only the real owner can do." },
      { at: "laptop", text: "check name, dates, issuer", say: "Does the name match what I asked for? Is it still valid? Do I trust who signed it? Any no stops the connection here." },
      { from: "laptop", to: "web", text: "Finished + first request", state: "done", say: "The laptop is satisfied and sends its request at once. One round trip for the whole handshake." },
    ],
  },
  tlsbad: {
    group: "tls", label: "An expired certificate", actors: LW,
    intro: "The same handshake, but somebody forgot to renew the certificate.",
    steps: [
      { from: "laptop", to: "web", text: "ClientHello", say: "Nothing unusual yet." },
      { from: "web", to: "laptop", text: "ServerHello, Certificate, Finished", say: "web shows a certificate whose end date has passed." },
      { at: "laptop", text: "expired since 1 April", state: "warn", say: "The date check fails. Everything else about it may be perfect." },
      { from: "laptop", to: "web", text: "Alert: certificate expired", state: "warn", say: "The client says why and hangs up. The network is fine, the server is up, port 443 is open. Only this check failed." },
    ],
  },
  /* SSH -------------------------------------------------------------- */
  ssh: {
    group: "ssh", label: "Logging in with a key", actors: ["laptop", "files"],
    intro: "The laptop opens a TCP connection to port 22 on files.",
    steps: [
      { from: "files", to: "laptop", text: "SSH-2.0-OpenSSH_9.6p1", say: "Both sides start by saying their version in plain text. You can see this line with the command nc files 22." },
      { from: "laptop", to: "files", text: "SSH-2.0-OpenSSH_9.6p1", say: "The laptop does the same." },
      { from: "laptop", to: "files", text: "key exchange: my half", say: "Then a key exchange, the same idea as in TLS." },
      { from: "files", to: "laptop", text: "my half + host key + signature", say: "The server signs the exchange with its host key. This is how you know that it is the same machine as last time." },
      { at: "laptop", text: "known_hosts: same key?", say: "The laptop looks the key up in ~/.ssh/known_hosts. First visit: it asks you. Changed key: it refuses, loudly." },
      { at: "laptop", text: "encryption on", state: "done", say: "Everything from here on is encrypted, including who you are." },
      { from: "laptop", to: "files", text: "I am root, with this public key", say: "Only now does the user come into it." },
      { from: "files", to: "laptop", text: "that key is allowed. Prove it", say: "The server finds the key in authorized_keys." },
      { from: "laptop", to: "files", text: "signature", say: "The laptop signs a value unique to this session with its private key. The key itself never leaves the laptop." },
      { from: "files", to: "laptop", text: "success", state: "done", say: "You are in. Shells, file copies and tunnels all run as channels inside this one connection." },
    ],
  },
  /* FTP -------------------------------------------------------------- */
  ftppassive: {
    group: "ftp", label: "FTP, passive mode", actors: [{ id: "laptop", label: "laptop" }, { id: "gw", label: "firewall" }, { id: "server", label: "FTP server" }],
    intro: "FTP uses one connection for commands and a second one for every file.",
    steps: [
      { from: "laptop", to: "server", text: "connect to port 21", say: "The control connection. Commands and replies travel on it as readable text." },
      { from: "laptop", to: "server", text: "USER ann / PASS secret", state: "warn", say: "The password crosses the network as plain text. Anyone on the path can read it." },
      { from: "laptop", to: "server", text: "PASV", say: "\"Where should I collect the file?\"" },
      { from: "server", to: "laptop", text: "227 (192,0,2,80,195,80)", say: "The server opens a port and says which: 195 × 256 + 80 = 50000." },
      { from: "laptop", to: "server", text: "connect to port 50000", say: "The laptop opens the second connection, outwards. Its own firewall is happy, because it started from inside." },
      { from: "laptop", to: "server", text: "RETR report.pdf", say: "The request goes over the control connection." },
      { from: "server", to: "laptop", text: "file, on port 50000", state: "done", say: "The file comes over the data connection, which then closes. The end of the connection is the end of the file." },
    ],
  },
  ftpactive: {
    group: "ftp", label: "FTP, active mode", actors: [{ id: "laptop", label: "laptop" }, { id: "gw", label: "firewall" }, { id: "server", label: "FTP server" }],
    intro: "The older way round: the server connects back to you.",
    steps: [
      { from: "laptop", to: "server", text: "connect to port 21, log in", say: "The same control connection." },
      { from: "laptop", to: "server", text: "PORT 192,168,10,20,200,10", say: "\"I am waiting on 192.168.10.20, port 51210. Bring it here.\" That is a private address, which means nothing outside the office." },
      { from: "laptop", to: "server", text: "RETR report.pdf", say: "The laptop asks for the file." },
      { from: "server", to: "gw", text: "connect to port 51210", state: "warn", say: "The server tries to open a connection into the office." },
      { at: "gw", text: "dropped", state: "warn", say: "To the firewall this is a stranger knocking. The login worked, and every transfer hangs. If FTP logs in but cannot list files, this is why." },
    ],
  },
  /* Email ------------------------------------------------------------ */
  smtp: {
    group: "email", label: "Delivering a message", actors: [{ id: "a", label: "bob's app" }, { id: "s1", label: "bob's server" }, { id: "dns", label: "DNS" }, { id: "s2", label: "ann's server" }],
    intro: "Bob writes to ann@harbor.example and presses Send.",
    steps: [
      { from: "a", to: "s1", text: "submit, port 587, logged in", say: "His app hands the message to his own mail server. He has to log in, or anyone could send mail in his name." },
      { at: "s1", text: "queued", say: "The server accepts it and puts it in a queue. As far as Bob's app is concerned, it is sent." },
      { from: "s1", to: "dns", text: "MX harbor.example?", say: "Who receives mail for harbor.example? That is a separate kind of DNS record." },
      { from: "dns", to: "s1", text: "10 mail.harbor.example", say: "The number is a preference. Lower is tried first." },
      { from: "s1", to: "s2", text: "connect to port 25", say: "Server to server is always port 25." },
      { from: "s1", to: "s2", text: "MAIL FROM, RCPT TO", say: "The envelope: who it is from and who it is for. The names you see in your mail program are written inside the message, and nothing here checks that they match." },
      { from: "s1", to: "s2", text: "DATA ... .", say: "Then the message itself, ending with a line that holds a single dot." },
      { at: "s2", text: "SPF, DKIM, DMARC, spam", say: "The receiver decides whether to believe the sender, using three more DNS records." },
      { from: "s2", to: "s1", text: "250 OK, queued", state: "done", say: "\"It is my responsibility now.\" Ann's app collects it later, over IMAP. No machine talked to its final reader at any point: mail is passed from hand to hand." },
    ],
  },
  /* File sharing ----------------------------------------------------- */
  nfs: {
    group: "files", label: "NFS version 4: reading a file", actors: ["laptop", "files"],
    intro: "A program on the laptop opens /mnt/shared/plan.txt. It has no idea that the disk is somewhere else.",
    steps: [
      { from: "laptop", to: "files", text: "LOOKUP shared, plan.txt; OPEN; GETATTR", say: "The laptop's kernel turns open() into messages. Version 4 packs several steps into one, to save round trips." },
      { from: "files", to: "laptop", text: "file handle, size, time", say: "A file handle is a claim ticket: from now on it means this file." },
      { from: "laptop", to: "files", text: "READ handle, from 0, 128 KB", say: "read() becomes READ. The request says exactly which bytes, so sending it twice does no harm." },
      { from: "files", to: "laptop", text: "data", state: "done", say: "The laptop keeps a copy in memory. A second read may not touch the network at all." },
      { from: "laptop", to: "files", text: "WRITE handle, from 0, 4 KB", say: "Writes are collected and sent a little later." },
      { from: "laptop", to: "files", text: "COMMIT, CLOSE", say: "When the program closes the file, everything must be safely on the server's disk. The next machine to open it will see the change." },
    ],
  },
  nfsdown: {
    group: "files", label: "NFS: the server vanishes", actors: ["laptop", "files"],
    intro: "The same mount, but the server has lost power.",
    steps: [
      { from: "laptop", to: "files", text: "READ handle, from 0", lost: true, say: "The request goes out and nothing comes back." },
      { from: "laptop", to: "files", text: "READ again", lost: true, say: "A \"hard\" mount, the default, never gives up. It repeats the request for ever." },
      { at: "laptop", text: "program stuck in state D", state: "warn", say: "The program is waiting inside the kernel for a disk. Ctrl+C may do nothing. Even the commands ls and df can hang if they touch the mount." },
      { from: "laptop", to: "files", text: "READ again", say: "Ten minutes later the server is back." },
      { from: "files", to: "laptop", text: "data", state: "done", say: "The read finishes as if nothing had happened. That is the reason for the stubbornness: no program saw an error, and no data was lost." },
    ],
  },
  smb: {
    group: "files", label: "SMB: opening a shared folder", actors: ["laptop", "files"],
    intro: "The laptop opens the share \\\\files\\shared, over TCP port 445.",
    steps: [
      { from: "laptop", to: "files", text: "NEGOTIATE: 3.1.1, 3.0, 2.1", say: "Which versions of SMB do you speak?" },
      { from: "files", to: "laptop", text: "3.1.1, signing on", say: "They agree on the newest that both know." },
      { from: "laptop", to: "files", text: "SESSION SETUP: ann", say: "Then who you are. SMB logs in a person. Classic NFS trusts the machine." },
      { from: "files", to: "laptop", text: "welcome", say: "The session exists." },
      { from: "laptop", to: "files", text: "TREE CONNECT \\\\files\\shared", say: "Next, which share." },
      { from: "laptop", to: "files", text: "CREATE plan.docx, with a lease", say: "Opening is called CREATE. The lease means \"tell me before anyone else changes it\", which lets the laptop cache safely." },
      { from: "files", to: "laptop", text: "handle + lease", state: "done", say: "If somebody else opens the file, the server first asks this laptop to send back its changes." },
    ],
  },
  /* IPv6 ------------------------------------------------------------- */
  slaac: {
    group: "ipv6", label: "A device makes its own address", actors: [{ id: "phone", label: "phone" }, { id: "all", label: "everyone" }, { id: "gw", label: "gw" }],
    intro: "The phone joins an IPv6 network. No server will hand it an address.",
    steps: [
      { at: "phone", text: "fe80::ff:fe00:1040", set: { phone: "fe80::..." }, say: "First it makes up a link-local address, good only on this network. It needs one to which the others can answer." },
      { from: "phone", to: "all", text: "is anyone fe80::ff:fe00:1040?", say: "Duplicate address detection: it asks whether the address is taken. Silence means it is free." },
      { from: "phone", to: "gw", text: "Router Solicitation", say: "\"Are there any routers here?\" It goes to the all-routers group, ff02::2." },
      { from: "gw", to: "phone", text: "Router Advertisement: 2001:db8:10::/64", say: "The router announces the network's prefix and offers itself as the way out." },
      { from: "phone", to: "all", text: "and 2001:db8:10::ff:fe00:1040?", say: "Prefix plus its own ending makes a complete address. The phone asks again whether it is taken." },
      { at: "phone", text: "2001:...:fe00:1040", state: "done", set: { phone: "2001:db8:10::..." }, say: "Silence again: the address is the phone's, and it is online. Nobody had to keep a list." },
    ],
  },
  /* HTTP ------------------------------------------------------------- */
  http1: {
    group: "http", label: "HTTP/1.1: one at a time", time: true, actors: LW,
    intro: "The connection is open. The page needs a style sheet and a picture.",
    steps: [
      { from: "laptop", to: "web", text: "GET /", ms: 0, say: "One request." },
      { from: "web", to: "laptop", text: "200 page", ms: 12, say: "One response." },
      { from: "laptop", to: "web", text: "GET /style.css", ms: 24, say: "On this connection, the next request waits until the last response is complete." },
      { from: "web", to: "laptop", text: "200 style", ms: 36, say: "Another round trip." },
      { from: "laptop", to: "web", text: "GET /photo.jpg", ms: 48, say: "And again. Browsers open about six connections side by side to get round this." },
      { from: "web", to: "laptop", text: "200 photo", ms: 60, state: "done", say: "The photo leaves at 60 ms, and all is there at 72 ms." },
    ],
  },
  http2: {
    group: "http", label: "HTTP/2: many at once", time: true, actors: LW,
    intro: "The same page over one HTTP/2 connection.",
    steps: [
      { from: "laptop", to: "web", text: "stream 1: GET /", ms: 0, say: "Every request gets a stream number." },
      { from: "web", to: "laptop", text: "stream 1: page", ms: 12, say: "The page arrives." },
      { from: "laptop", to: "web", text: "stream 3: style, stream 5: photo", ms: 24, say: "Both requests leave together. There is no need to wait for one before asking for the other." },
      { from: "web", to: "laptop", text: "3: style, 5: photo, mixed", ms: 36, state: "done", say: "The responses are cut into frames and mixed on one connection. They leave at 36 ms, and all is there at 48 ms." },
    ],
    end: "One weakness is left. All the streams share one TCP connection, so one lost packet stops every stream until it is resent. That is what HTTP/3 fixes, by running on QUIC.",
  },
  /* BGP/tunnels etc -------------------------------------------------- */
  traceroute: {
    group: "traceroute", label: "How traceroute works", actors: [{ id: "laptop", label: "laptop" }, { id: "gw", label: "gw" }, { id: "isp1", label: "isp1" }, { id: "isp2", label: "isp2" }, { id: "web", label: "web" }],
    intro: "traceroute wants a list of the routers between here and web. No router keeps such a list, so it tricks each one into speaking.",
    steps: [
      { from: "laptop", to: "gw", text: "to web, TTL 1", say: "The first packet is allowed one hop only." },
      { from: "gw", to: "laptop", text: "time exceeded", state: "warn", say: "gw lowers the TTL to 0, throws the packet away and says so. The complaint comes from 192.168.10.1, and that is hop 1." },
      { from: "laptop", to: "isp1", text: "to web, TTL 2", say: "The next packet may live for two hops." },
      { from: "isp1", to: "laptop", text: "time exceeded", state: "warn", say: "isp1 complains. That is hop 2: 203.0.113.1." },
      { from: "laptop", to: "isp2", text: "to web, TTL 3", say: "Three hops." },
      { from: "isp2", to: "laptop", text: "time exceeded", state: "warn", say: "Hop 3: 198.51.100.2." },
      { from: "laptop", to: "web", text: "to web, TTL 4", say: "Four hops are enough to arrive." },
      { from: "web", to: "laptop", text: "port unreachable", state: "done", say: "web answers differently, because nothing listens on that odd port. A different answer means that the end has been reached." },
    ],
  },

  /* A fault in a chain of machines ----------------------------------- */
  chainok: {
    group: "chain", label: "A healthy request", time: true, actors: ["visitor", "front", "app", "data"],
    intro: "One click, and three machines work for it, each on behalf of the one before it. The times are in milliseconds.",
    steps: [
      { from: "visitor", to: "front", text: "price of tea?", ms: 0, say: "The visitor knows only front." },
      { at: "front", text: "id=6cb00d90", ms: 25, state: "new", say: "front gives the request a number. From now on everybody writes this number into their log." },
      { from: "front", to: "app", text: "price? 6cb00d90", ms: 26, say: "front can't answer, so it asks app. Its own clock is running, because it is waiting now." },
      { from: "app", to: "data", text: "6cb00d90 tea", ms: 28, say: "app can't answer either. Now two of them are waiting, for the same thing." },
      { at: "data", text: "works 20 ms", ms: 29, say: "Here is the only real work." },
      { from: "data", to: "app", text: "3.00", ms: 49, say: "data has needed 20 ms and writes this down." },
      { from: "app", to: "front", text: "3.00", ms: 51, say: "app writes down: total 23, and 21 of it were spent waiting for data." },
      { from: "front", to: "visitor", text: "3.00", ms: 53, state: "done", say: "front writes down: total 27, and 27 of it were spent waiting for app. Three logs, three different numbers, and all of them are true." },
    ],
    end: "Whoever stands in front counts the time of everybody behind.",
  },
  chainjoint: {
    group: "chain", label: "data has never heard of it", time: true, actors: ["visitor", "front", "app", "data"],
    intro: "Somebody has changed a security group. Packets from app to data are thrown away now. The times are in milliseconds.",
    steps: [
      { from: "visitor", to: "front", text: "price of tea?", ms: 0, say: "As always." },
      { from: "front", to: "app", text: "price?", ms: 26, say: "As always." },
      { from: "app", to: "data", text: "SYN", ms: 28, lost: true, say: "The question doesn't arrive. app can't know this. It only knows that nobody answers." },
      { from: "app", to: "data", text: "SYN", ms: 1050, lost: true, say: "It tries again, and then again." },
      { at: "app", text: "gives up", ms: 4028, state: "warn", say: "Its patience is 4 seconds. It writes down: waited 4.0 seconds for data. A graph of this looks exactly as if data were slow." },
      { from: "app", to: "front", text: "503", ms: 4030, say: "app says honestly that it has nothing." },
      { from: "front", to: "visitor", text: "503", ms: 4032, say: "The visitor blames front, front blames app, app blames data." },
      { at: "data", text: "no line", ms: 4060, state: "done", say: "And in data's log, there is no line about this request. So data wasn't slow: the question never reached it. The fault lies between the two." },
    ],
  },
  chainorder: {
    group: "chain", label: "Patience in the wrong order", time: true, actors: ["visitor", "front", "app", "data"],
    intro: "data needs 8 seconds today. front waits 6 seconds for app, and app waits 20 seconds for data.",
    steps: [
      { from: "visitor", to: "front", text: "price of tea?", ms: 0, say: "The clock of front starts: 6 seconds." },
      { from: "front", to: "app", text: "price?", ms: 26, say: "The clock of app starts: 20 seconds." },
      { from: "app", to: "data", text: "tea", ms: 28, say: "data begins, and it will take 8 seconds." },
      { from: "front", to: "visitor", text: "504", ms: 6026, state: "warn", say: "front has lost its patience. The visitor gets a 504 and has already gone, or clicks again." },
      { from: "data", to: "app", text: "3.00", ms: 8030, say: "Two seconds later the answer is ready. data has done all the work." },
      { at: "app", text: "200 for nobody", ms: 8032, state: "warn", say: "app writes a cheerful 200 into its log. For app, everything went well. It has worked for somebody who left long ago." },
    ],
    end: "The one in front must wait longer than everybody behind it together.",
  },
  chainretry: {
    group: "chain", label: "Everybody tries three times", time: true, actors: ["visitor", "front", "app", "data"],
    intro: "data is busy, and a question takes 1.2 seconds. app waits 1 second and then tries again, three times altogether.",
    steps: [
      { from: "front", to: "app", text: "price?", ms: 0, say: "One question of one visitor." },
      { from: "app", to: "data", text: "tea (1)", ms: 2, say: "First attempt. data begins." },
      { from: "app", to: "data", text: "tea (2)", ms: 1002, say: "No answer yet, so app hangs up and asks again. But data does not notice. It is still working on the first one, and this one has to wait." },
      { from: "data", to: "app", text: "3.00", ms: 1202, lost: true, say: "The first answer is ready. Nobody is listening there any more." },
      { from: "app", to: "data", text: "tea (3)", ms: 2002, say: "Third attempt. data is working on the second." },
      { from: "app", to: "front", text: "503", ms: 3002, state: "warn", say: "app gives up. For one visitor, data had to do the work three times, and every single answer came too late." },
    ],
    end: "Retries help against a lost packet. Against a slow machine they are more work for the one who has too much already.",
  },
};
