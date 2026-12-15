# Section 2 – Computer Networks, Internet, World Wide Web, Edge Computing, and Clouds
*Reading 3, Section 2 (2.1–2.4)*

---
## 1. Stage 1 – Plain-English mental model

**A network is a road system for messages.** Chop every message into small labelled parcels. Each parcel carries a destination address, and the roads and sorting depots pass it along until it arrives. At the end, the parcels are put back in order.

- **Sizes of road system:** a **personal** one (your desk, a few metres), a **building/campus** one, a **city** one, a **country-or-world** one.
- **Depots:** a **router** is the big depot that decides which *road out of town* a parcel takes using the street address (IP). A **switch** is the mail room inside one building, using the personal ID tag on each door (MAC). A **hub** is a dumb mail room that shouts every parcel to everyone. A **modem** is a translator between the phone-line language and the computer language.
- **Rule books ("protocols"):** one rule book says "check every parcel arrived and in order" (TCP). One says "put the address on each parcel" (IP). One says "this is how you ask for and send web pages" (HTTP; HTTPS = same but in a locked box). One says "this is how mail servers pass email to each other" (SMTP).
- **Addresses:** like phone numbers. The old style has four small numbers (192.168.1.1) and we are running out, so the new style is a much longer number.
- **Speed words:** the **widest** the road could carry (bandwidth), what actually got through on the day (throughput), and how long one parcel takes door to door (latency).
- **Shapes of wiring:** two houses with a private lane; everyone on one shared street; everyone connected to a central roundabout; a circle; a tree of roundabouts; everybody to everybody; or a mix.

**The Internet vs. the Web.** The **Internet** is the *roads and depots* themselves. The **Web** is just *one thing that travels on those roads*: linked pages you open in a browser. Email also uses the roads but isn't the Web.

**Edge vs. cloud.** Imagine a shop. The **cloud** is a giant warehouse far away with endless shelves you rent by the hour, great for big jobs. The **edge** is a little stockroom right behind the counter, great when you need an answer *now* (a traffic light can't wait for a round trip to the warehouse). Smart setups use both.

---
## 2. Stage 2 – Academic translation

### 2.1 Computer networks
**Network types:** **LAN** (small area; building/campus; typically **Ethernet**); **WAN** (multiple cities/countries; carriers such as telephone companies or satellites); **MAN** (a city or large campus; bridges several LANs with a high-speed backbone); **PAN** (a few metres, personal use).

**Hardware:** **Router** (forwards packets between networks → creates an internetwork; uses **IP addresses**); **Switch** (connects devices within a LAN; uses **MAC addresses**); **Hub** (connects Ethernet devices so they act as a single network segment); **Modem** (converts between digital and analog for phone lines).

**Protocols** (rules for sending/receiving data; each sits at a layer of the **OSI** or **TCP/IP** model): **TCP** (reliable, ordered, error-checked stream of packets); **IP** (addresses and routes each packet); **HTTP/HTTPS** (web page transfer; HTTPS adds security); **SMTP** (email routing between mail servers).

**IP addressing:** an IP address uniquely identifies a host or network interface. **IPv4** = four numbers 0–255 separated by dots (e.g. 192.168.1.1). **IPv6** = eight groups of four hexadecimal digits separated by colons (e.g. 2001:0db8:85a3:0000:0000:8a2e:0370:7334), developed because IPv4 addresses are running out. **Subnetting** = dividing a network into two or more networks → manages traffic, improves routing efficiency.

**Data transfer elements:** **Bandwidth** (maximum rate, Mbps/Gbps); **Throughput** (actual successful rate, often lower due to latency, congestion, packet loss); **Latency** (time for a packet to go from source to destination; affected by distance and network speed).

**Network security (basic):** **Firewalls** (block unauthorised access, allow outward communication); **Encryption** (only holders of the key can read); **Access control** (authorised users, authentication by passwords etc.).

**Topology** = physical or logical arrangement of devices. **Physical** = actual cable/hardware layout; **logical** = how data flows.

| Topology | Description | Strengths | Weaknesses |
|---|---|---|---|
| **Point-to-point** | Direct link between two nodes | High performance (dedicated link); highly reliable (few failure points) | Not scalable beyond two devices without extra hardware |
| **Bus** | All devices on one shared cable; data travels both ways | Easy to add nodes; low cable cost; simple | Collisions hurt performance; if the bus fails the whole network fails |
| **Star** | Every device connects to a central hub/switch | Good performance; one link failing doesn't affect others; scalable | More cable than bus; **central hub failure takes the whole network down** |
| **Ring** | Circular; each device has exactly two neighbours | Packets circulate, simplifying routing; can retransmit; moderately scalable | Unidirectional flow causes delays; one break can fail the network unless redundant |
| **Tree** | Hierarchy combining star and bus; root node with branches | Scalable, ideal for large/corporate networks; hierarchy simplifies fault isolation and management | Failure of the main bus/root downs segments; higher cabling cost and complexity |
| **Mesh** | Every device connected to every other (full) or some (partial) | Extremely reliable (multiple paths); excellent performance | Very costly (cabling and ports); hard/expensive to expand |
| **Hybrid** | Two or more topologies combined | Flexible, scalable, tailored to departments | Complex to design/manage; potentially higher cost |

### 2.2 Brief history (dates are exam favourites)
- **1960s:** **J.C.R. Licklider (MIT)** envisioned a "**Galactic Network**".
- **1969:** **ARPANET** (Advanced Research Projects Agency Network), funded by the **U.S. Department of Defense**, linking research labs and universities; considered the practical inception of the Internet.
- **1970s:** **TCP/IP** developed by **Vint Cerf and Bob Kahn**; officially adopted **1983**.
- **1980s:** **DNS** created; **NSFNET** (National Science Foundation backbone) expanded access. Early **1990s:** opened to commercial use.
- **1989:** **Sir Tim Berners-Lee** (CERN) proposed the Web. **1990:** first web server, browser and pages. He introduced **HTML, HTTP, URLs**.
- **1991:** Web released to the public (**August 23, 1991**).
- **1993:** **Mosaic** browser (also Netscape Navigator later). **1994:** **W3C** founded at MIT.
- **Mid–late 1990s:** dot-com boom; bubble burst **2000**. **2004–present:** **Web 2.0** (AJAX, social media, mobile web).

### 2.3 Concepts of the Internet and the Web
**Internet** = vast network of networks (private, public, academic, business, government) using electronic, wireless and optical technologies; purpose is seamless exchange of information regardless of location. **Structure:** end devices/clients; **servers**; routers and switches; transmission media (copper, fibre-optic, wireless); **ISPs**; protocols (TCP/IP); **DNS** (translates domain names to IP addresses).
**Current technology:** **5G** (faster, lower latency, more devices), **IoT** (new functionality but security concerns), cloud computing, AI/ML in internet services.
**Impact:** communication; information access; economy; social dynamics (privacy concerns, **digital divide**, misinformation).

**World Wide Web** = a system of interlinked hypertext documents accessed via the Internet using a browser. **Structure:** web pages (HTML), web servers, web browsers, URLs, HTTP, hyperlinks.
**Current technology:** **HTML5** (native video/audio), **CSS3 and JavaScript**, **responsive design**, **WebAssembly** (near-native speed in browsers), **Progressive Web Apps (PWAs)**, emphasis on **HTTPS**.
**Challenges:** (1) **cyber threats** (malware, phishing, ransomware) and data privacy/tracking without consent; (2) **accessibility** (digital divide; web accessibility for people with disabilities); (3) **regulation and censorship**, plus **net neutrality** (treating all data equally); (4) **performance** (speed, scalability, reliability varying by location, ISP, traffic).

### 2.4 Edge and cloud computing
**Edge computing** = processing data geographically closer to where it is created instead of only in a central data centre. Components: **edge devices** (entry points into enterprise/provider core networks: routers, routing switches, IADs, multiplexers, WAN/MAN access devices); **edge servers** (local computers providing compute near the source); **IoT**. Benefits: **latency reduction, bandwidth savings, privacy enhancement** (less data in transit means less interception risk).
Tools: Cisco routers, HPE Edgeline; AWS Greengrass, Azure IoT Edge, Google Cloud IoT Edge.

**Cloud computing** = delivering servers, storage, databases, networking, software, analytics and intelligence over the Internet. **Service models:** **IaaS** (infrastructure: low-level resources behind APIs), **PaaS** (hardware and software tools, typically for application development), **SaaS** (software delivered over the Internet, on demand, usually subscription). **Virtualisation** (VMs or containers) maximises hardware use.
**Characteristics:** scalability, **multi-tenancy** (shared infrastructure with isolated data), accessibility, **resource pooling**, **load balancing**, **elasticity** (automatic add/remove of resources), automation.
**Platforms:** **AWS** (vast tools, reliable, global; complex), **Azure** (Microsoft integration, hybrid cloud; learning curve), **GCP** (analytics/ML; smaller market share), **IBM Cloud** (AI focus, hybrid; expensive), **Oracle Cloud** (databases/enterprise; less flexible).
**Smart-city case:** edge = local real-time traffic sensor/camera processing; cloud = city-wide storage/analysis (Cisco Kinetic manages edge-to-multi-cloud; IBM Watson IoT).

### Vocabulary Bridge
| Plain-English | Formal term |
|---|---|
| Road system | **Network** |
| Parcel | **Packet** |
| Big depot / mail room / dumb mail room | **Router / switch / hub** |
| Street address vs. door ID tag | **IP address vs. MAC address** |
| Rule book | **Protocol** (TCP, IP, HTTP, SMTP) |
| Widest the road could carry | **Bandwidth** |
| What actually got through | **Throughput** |
| Door-to-door time | **Latency** |
| Phone book (names → numbers) | **DNS** |
| Locked box | **Encryption / HTTPS (TLS/SSL)** |
| Shape of wiring | **Topology** |
| Giant rented warehouse | **Cloud computing** |
| Stockroom behind the counter | **Edge computing** |
| Renting empty land / a workshop / a finished tool | **IaaS / PaaS / SaaS** |
| Warehouse grows and shrinks by itself | **Elasticity** |

### Python snippet (DNS + a tiny web request)
```python
import socket, urllib.request            # standard-library networking tools

ip = socket.gethostbyname("example.com") # DNS lookup: domain name -> IPv4 address
print("example.com lives at", ip)

# HTTP request: ask a web server for a page, and read the status + start of the HTML
with urllib.request.urlopen("https://example.com") as response:   # HTTPS = HTTP + TLS
    print(response.status)               # 200 means OK
    print(response.read(60))             # first 60 bytes of the HTML document
```

---
## 3. What to remember
- **Network types:** LAN, WAN, MAN, PAN (know scope + example for each).
- **Devices:** router (IP), switch (MAC), hub, modem.
- **Protocols:** TCP (reliable), IP (address/route), HTTP/HTTPS, SMTP.
- **IPv4:** 4 numbers 0–255; **IPv6:** 8 groups of 4 hex digits.
- **Bandwidth / throughput / latency** definitions.
- **7 topologies:** point-to-point, bus, star, ring, tree, mesh, hybrid; for each: performance, scalability, reliability.
- **Timeline:** 1960s Licklider · 1969 ARPANET · 1970s TCP/IP (Cerf & Kahn) → adopted 1983 · 1989 Berners-Lee proposal · Aug 23 1991 Web public · 1993 Mosaic · 1994 W3C · 2000 dot-com bubble burst · 2004 Web 2.0.
- **Web building blocks:** HTML, HTTP, URL (invented by Berners-Lee).
- **Web challenges (4):** cyber threats/privacy, accessibility, regulation/censorship/net neutrality, performance.
- **Edge benefits (3):** latency, bandwidth, privacy.
- **Cloud models (3):** IaaS, PaaS, SaaS. **Cloud characteristics (7):** scalability, multi-tenancy, accessibility, resource pooling, load balancing, elasticity, automation.
- **Cloud vendors:** AWS, Azure, GCP, IBM Cloud, Oracle Cloud.

## 4. Exam pitfalls
- **Internet ≠ Web.** Internet = infrastructure/network of networks; Web = a service (hypertext documents) running on it. Email and file transfer use the Internet but are not the Web.
- Router uses **IP**; switch uses **MAC**. Don't swap.
- **Bandwidth is a maximum; throughput is actual.** Say "throughput ≤ bandwidth".
- Star topology: reliable against *one link* failing, but the **central hub is a single point of failure**. Cover both halves.
- Elasticity (automatic) is not the same as scalability (ability to grow). Resource pooling and multi-tenancy are related but different.
- Edge doesn't *replace* cloud; they are **complementary**.
- Don't give dates without names: 1969 ARPANET, 1989 Berners-Lee, 1991 public release.

## 5. Connections
- **← Section 1:** VMs/hypervisors are the technology under IaaS; AWS EC2.
- **→ Section 3:** big data uses cloud services and data centres.
- **→ Section 4:** firewalls, encryption, DDoS, HTTPS/TLS, RSA.
- **→ Section 5/6/7:** metaverse and e-commerce rely on edge/cloud; AI training needs cloud/GPUs.
- **→ Section 8:** digital divide, net neutrality, privacy.

## 6. Practice questions (UNGRADED PRACTICE – my own wording)
**Structure:** definition → components (each with an example) → advantage/limitation → conclusion.

**Q1. Compare the Internet and the World Wide Web.**
*Model answer.* The Internet is a global network of networks (private, public, academic, business, government) linked by electronic, wireless and optical technologies; its purpose is seamless exchange of data regardless of location. Its structure comprises end devices, servers, routers and switches, transmission media, ISPs, protocols such as TCP/IP, and DNS. The World Wide Web is a system of interlinked hypertext documents accessed over the Internet via browsers; it uses HTML pages, web servers, browsers, URLs, HTTP and hyperlinks. The Internet began as ARPANET in 1969 and TCP/IP was adopted in 1983; Tim Berners-Lee invented the Web in 1989 and it was released publicly in 1991. In conclusion, the Web is one application that runs on the Internet; the Internet also carries email, file transfer and more.

**Q2. Describe three network topologies and compare their reliability.**
*Model answer.* Pick e.g. star, bus, mesh. Star: all devices connect to a central hub/switch; one link failing doesn't affect others, but hub failure downs the network. Bus: all devices share one cable; cheap and easy to extend, but collisions and a single cable failure bring everything down. Mesh: every device connects to every other; multiple paths make it extremely reliable but costly and hard to expand. Conclusion: the choice trades reliability and performance against cost and scalability.

**Q3. Explain edge computing and cloud computing and how they complement each other.** Define each; give 3 benefits of edge (latency, bandwidth, privacy) and the cloud models (IaaS/PaaS/SaaS) + characteristics; finish with the smart-city traffic example (edge processes sensor data locally; cloud does city-wide analysis).

## 7. Active-recall question
*Without looking:* A traffic-light system must react within milliseconds, but also needs city-wide monthly statistics. Which parts belong at the **edge** and which in the **cloud**, and which of the three edge benefits justifies each choice?
