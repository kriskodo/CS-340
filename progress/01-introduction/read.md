# 01 · Read — K&R §1.1–§1.2

Sections covered by Lecture 1.

## Sections
- [x] §1.1 What Is the Internet?
- [x] §1.2 The Network Edge

## Big ideas
- End systems vs. communication links vs. routers/switches
- Access networks: DSL, cable, FTTH, cellular, WiFi
- Physical media: twisted pair, coax, fiber, radio
- What a protocol is (syntax + semantics + timing)

## Notes
End systems are connected by a network of communication links and packet switches.
Coaxial cables, copper wibe, optical fiber and radio spectrum. Speed of data delivery is called transmission rate - bits/s.
The sending side segments the data and adds header bytes to each segment. Those packages/segments are called packets. They are sent to a destination, where they are reassembled. Segmenting data into packets enables efficient link sharing between many senders, cheap retransmission when bits get corrupted, parallel routing across different paths, and conformance to hardware frame-size limits — all of which would be impossible if you sent the entire payload as one giant unit. Sometimes bits can get corrupted due to electrical noise, wifi interference, bad cable. If corrupt, throw away and ask sender to re-transmit. But we retransmit just 1 KB, not 1 GB. This is why the segmentation exists. A router/switch takes a packget on incoming communcation link and it forwards it to outgoing communication link. The sequence of communication links is callet a route or a path. A nice analogy of packet-switched networks (just an internet network) are similar to transportation networks like highways, roads and intersections.

1. At sending warehouse, large cargo is segmented and loaded onto trucks.
2. The trucks indepentently use highways and roads to reach destination warehouses.
3. At destination warehouse, the cargo is unloaded and grouped with the rest of the cargo arriving from the same shipment.

This maps to the internet in the following way:
1. Packets === trucks
2. Communication links === highways and roads
3. Packet switches (router or switch) === intersections
4. End systems === buildings

End systems use ISP's (telephone companies, corporate ISP's, unviresity, wifi, airports, cellular, etc...) to access the Internet. So end systems connect to routers who are part of some ISP.

The way packets are sent and received among routers and end systems is controlled by protocols. Most important protocols are collectively known as TCP/IP. Transmission Control Protocol and Internet Protocol.
1. IP Protocol - Specifies the format of packets among routers and end systems.

Given the importance of protocols to the Internet, it’s important that everyone 
agree on what each and every protocol does, so that people can create systems and 
products that interoperate. Internet standards are created for this. They are developed by IETF (Internet Engineering Task Force). The documents are called RFC's (Request for comments).

End systems attached to the Interned provide a socket interface that specifices how a program running on one end system asks the Internet infrastructure to deliver data to a specific destination program running on another end system. Just like if a person needs to send a letter to another person, the postal service requires a letter, an envelope and the full name,address and zip code on the envelope. Also seal the envelope and put a stamp on it. Then it goes to a mailbox. So those are the rules of the postal service mailbox, this is the interface (the set of rules). In the same way, the Internet has a socket interface that the program semding data must follow to have the Internet deliver the data to the program that will receive it.

## End-of-section problems
-
