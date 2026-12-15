# Section 1 – Systems Software and Virtual Machines
*Reading 3, Section 1 (1.1–1.5)*

---
## 1. Stage 1 – Plain-English mental model

**A computer is a stack of helpers, each hiding the mess below it.** Think of a restaurant.
- The **kitchen equipment** (ovens, fridges, knives) is the raw physical stuff.
- The **head chef** decides who uses which oven and when, keeps cooks from bumping into each other, and keeps track of the pantry. Cooks never touch the gas lines; they ask the chef.
- The **dishes people order** (the menu) are what customers actually care about.
- The customer just says "I'll have the soup." They never think about ovens or gas.

In a computer: the equipment is the physical parts (the thinking chip, the short-term memory, storage, keyboard, screen). The head chef is the **operating system**. The menu items are **apps**. The customer is **you**.

**Why a head chef?** If every app grabbed the oven directly there would be fights and fires. One manager that hands out time, space and access makes the whole kitchen safe and fair. It also means an app only needs to know "ask the manager", not how every oven model works.

**Now the "virtual" part.** Imagine one big kitchen building, but you wall it into several *pretend* restaurants. Each pretend restaurant has its own chef, menu and customers, and can't see into the others. If one catches fire, the other rooms are fine. A **manager of managers** stands at the building level and decides how much of the real equipment each room gets. Rooms can be photographed (so you can return to how they looked yesterday), photocopied (to make an identical room fast), and moved. That is a virtual machine setup: many pretend computers sharing one real one.

**Inside the head chef's office** the chef's job is layered too: a core that touches the equipment, a set of services (starting jobs, filing, handling devices, sharing time and space, passing messages, guarding doors, spotting mistakes, keeping a tally of who used what), a "request window" apps use to ask for those services, and a front counter you talk to (windows and icons, typed commands, or touch).

---
## 2. Stage 2 – Academic translation

### 2.1 Abstract view of a computer system (1.1)
Three layers (Figure 3-1): **hardware → operating system → application systems/programs → user**. Each layer *abstracts* the one below, so layers can change independently; this simplifies development, improves security and user experience (separation of concerns).

- **Hardware layer:** CPU, memory (RAM and storage), I/O devices (keyboard, mouse, display, printer).
- **RAM and the CPU:** RAM is much faster than HDD/SSD but slower than CPU caches. More/faster RAM gives (a) quicker **data access** (CPU loads data from RAM into caches; cache efficiency depends partly on RAM latency/speed), (b) better **multitasking** (each running program needs memory), (c) better **integrated graphics** performance (integrated GPUs share system RAM instead of dedicated VRAM).
- **OS layer** (mediator between applications and hardware): resource management, process management, file-system management, security and access control, device drivers.
- **Application layer** includes SDKs, web browsers, compilers/interpreters, virtual machines.
- **Inter-layer relationships:** hardware ↔ OS (OS manages resources, translates high-level operations into machine commands); OS ↔ applications (via **system calls**, in a secure and controlled way, so apps can't interfere with each other); users ↔ applications (friendly interface hides OS/hardware complexity).

### 2.2 System software, OS and VMs (1.2)
- **System software:** software that manages hardware and provides basic functionality for applications: OS, **utility programs** (virus scanning, cleanup, file management), system management tools.
- **Operating system:** core of system software; process, memory, I/O and device management. The **kernel** is the most fundamental part, interacting directly with hardware (memory, processes, peripherals).
- **VM architecture:** a **hypervisor (VMM)** (software, firmware or hardware) creates and manages VMs; it runs directly on the hardware *or* on top of a host OS. **Virtual hardware** (virtual CPUs, memory, disks, devices) is mapped to real hardware by the hypervisor. **Guest OSs** are installed on VMs, each possibly different and isolated.
- **OS features/advantages:** abstraction, resource management, process isolation, stability and reliability, security, user-friendly interface.
- **VM features/advantages:** isolation, snapshotting, cloning, efficiency, agility and flexibility, cost-effectiveness.

### 2.3 Structure of the OS (1.3, Figure 3.2)
Layers: user interfaces → system calls → services → operating system → hardware.
- **Eight OS responsibilities/services:** program execution, file systems, I/O operations, resource allocation, communication, protection and security, error detection, accounting.
- **System calls:** the interface letting user-level applications access OS services (read a file, send data over a network, open a process); critical for protected resources.
- **User interfaces:** GUI, touch screen, command line, keyboard and mouse input.

### 2.4 Typical system software (1.4)
| OS | Kernel | GUI | Hardware | Cost/customisation |
|---|---|---|---|---|
| **Windows** | **Hybrid** | Windows Shell (Start menu, taskbar, desktop) | Widest hardware/software support; preferred for gaming and professional software | Commercial licence; limited customisation |
| **macOS** | **XNU** ("X is Not Unix"), hybrid: **Mach** (memory, processes, IPC) + **BSD** components | **Aqua** | Apple hardware only | Less customisable than Linux |
| **Linux** | **Monolithic**; modules can be loaded/unloaded dynamically | No standard GUI: desktop environments **GNOME, KDE, Xfce** | Wide range incl. older hardware; may struggle with new proprietary hardware lacking drivers | Open source, generally free, highly customisable |

- **Utility software examples:** Norton Utilities, CCleaner. **Device driver examples:** NVIDIA/AMD graphics drivers, Intel chipset drivers.
- **Type 1 (bare-metal) hypervisors:** VMware ESXi, Microsoft Hyper-V, Citrix Hypervisor.
- **Type 2 (hosted) hypervisors:** Oracle VM VirtualBox, VMware Workstation, Parallels Desktop.

### 2.5 VM management platforms (1.5)
| Platform | Advantages | Weaknesses |
|---|---|---|
| **VMware vSphere** | Comprehensive features (VMotion live migration, Storage VMotion, High Availability, Distributed Resource Scheduler); strong ecosystem | Cost; complexity/steep learning curve |
| **Microsoft Hyper-V** | Cost-effective (included with Windows Server); Windows integration | Less flexible in non-Windows environments; limited features in standard edition |
| **Citrix Hypervisor** | Optimised for **VDI** (XenDesktop, XenApp); strong security | Niche focus; depends on Citrix ecosystem |
| **Amazon EC2 (AWS)** | **Elasticity**; broad features (Auto Scaling, Elastic Load Balancing) | Cost complexity; steep learning curve; global reach/regions help performance |

Selection rule: vSphere/Hyper-V suit enterprise data centres; Citrix suits virtual desktops; AWS suits cloud flexibility/scalability.

### Vocabulary Bridge
| Plain-English phrase | Formal term |
|---|---|
| Head chef | **Operating system** (kernel at its core) |
| The chef's core that touches the equipment | **Kernel** |
| Request window apps use | **System call** |
| Manager of managers | **Hypervisor / Virtual Machine Monitor (VMM)** |
| Pretend restaurant | **Virtual machine (guest OS + virtual hardware)** |
| Photograph of a room | **Snapshot** |
| Photocopy of a room | **Clone** |
| Rooms can't see each other | **Isolation / process isolation** |
| Hidden mess below | **Abstraction** |
| Building with a manager directly on the bare floor | **Type 1 / bare-metal hypervisor** |
| Manager who is a guest in someone else's kitchen | **Type 2 / hosted hypervisor** |
| Maintenance crew (virus scan, cleanup) | **Utility programs** |
| Translators for each piece of equipment | **Device drivers** |

### Python snippet (a system call in action)
```python
# Python itself asks the OS to do the work through system calls.
import os                      # 'os' = Python's door to operating-system services

with open("notes.txt", "w") as f:   # open() -> OS file-system service (a system call under the hood)
    f.write("hello")                # write() -> OS I/O operation via the device driver

print(os.getpid())             # the OS's process ID for THIS running program (process management)
print(os.name, os.cpu_count()) # OS family name and number of CPU cores the OS reports
```

---
## 3. What to remember
- **Layers:** hardware → OS → applications → users (Figure 3-1). OS = **mediator**.
- **OS functions (Section 1.1):** resource management, process management, file system management, security/access controls, device drivers.
- **OS services (Section 1.3, list of 8):** program execution, file systems, I/O operations, resource allocation, communication, protection and security, error detection, accounting.
- **Three links between layers:** system calls (apps→OS); OS abstracts hardware; apps hide complexity from users.
- **VM components (3):** hypervisor/VMM, virtual hardware, guest OSs.
- **VM advantages (6):** isolation, snapshotting, cloning, efficiency, agility/flexibility, cost-effectiveness.
- **OS advantages (6):** abstraction, resource management, process isolation, stability/reliability, security, user-friendly interface.
- **Kernels:** Windows = hybrid; macOS = XNU (Mach + BSD, hybrid); Linux = monolithic.
- **Type 1 examples:** ESXi, Hyper-V, Citrix Hypervisor. **Type 2 examples:** VirtualBox, VMware Workstation, Parallels.
- **User interface types:** GUI, touch, command line, keyboard/mouse.
- **RAM:** faster than disks/SSDs, slower than CPU caches; affects data access speed, multitasking, integrated graphics.

## 4. Exam pitfalls
- Don't say "hypervisor = virtual machine." The hypervisor *creates and manages* VMs; VMs are what it creates.
- Don't mix up **Type 1** (runs directly on hardware, "bare metal") and **Type 2** (runs on a host OS).
- Hybrid vs. monolithic kernel: Linux is *monolithic*, not hybrid.
- "Kernel" ≠ "operating system". Kernel is the most fundamental *part* of the OS.
- A system call is not the same as a user interface: system calls serve *programs*; UIs serve *users/other systems*.
- When asked for "features **and** advantages", give both the feature name and *why it helps* (e.g. isolation → one VM crashing doesn't affect others).
- Count items: the reading lists 6 VM advantages and 8 OS services; students lose marks by dropping items.

## 5. Connections
- **→ Section 2:** cloud IaaS/virtualisation is built on VMs and hypervisors; AWS EC2 appears here and again in cloud computing.
- **→ Section 4:** OS security/access control, isolation, and authentication/authorisation.
- **→ Section 5/7:** GPUs and graphics drivers; AI needs GPU hardware.
- **← Unit 1/3:** abstraction (Unit 1) is the organising idea; compilers/interpreters (Unit 3) sit in the application layer.

## 6. Practice questions (UNGRADED PRACTICE – my own wording; the official Unit 4 guide questions were not uploaded)
**Model-answer structure:** (1) definition, (2) components/features with one example each, (3) comparison or limitation, (4) one-sentence conclusion.

**Q1. Describe the layered, abstract view of a computer system and explain the role of the operating system.**
*Model answer.* A computer system is organised as layers: hardware at the bottom, the operating system above it, application programs above that, and users at the top. Each layer hides the complexity of the layer below, so changes in one layer don't break the others; this separation of concerns simplifies development, improves security and user experience. The hardware layer contains the CPU, memory (RAM and storage) and I/O devices. The OS is the mediator between applications and hardware; it provides resource management, process management, file-system management, security and access control, and device drivers. Applications request OS services through system calls (e.g. reading a file), and the OS grants them in a controlled way so programs cannot interfere with each other. In conclusion, the OS lets users and developers use the hardware without knowing its details.

**Q2. What is a virtual machine? Explain its architecture and advantages.**
*Model answer.* A virtual machine is a software-emulated computer that lets a program or OS run as if on a physical machine. Its architecture has three components: the hypervisor (VMM), which creates and manages VMs and runs directly on hardware (Type 1, e.g. VMware ESXi) or on a host OS (Type 2, e.g. VirtualBox); virtual hardware (virtual CPUs, memory, disks) mapped to real resources; and guest operating systems, each isolated. Advantages: isolation, snapshotting, cloning, efficiency, agility/flexibility, cost-effectiveness. In conclusion, VMs let one physical machine safely serve many environments, which is why they underpin data centres and the cloud.

**Q3. Compare Windows, macOS and Linux.** Use the table in 2.4 and finish with a sentence on which suits which user (Windows: broad compatibility/gaming; macOS: integrated experience on Apple hardware; Linux: free, customisable, servers/developers).

## 7. Active-recall question
*Without looking:* Name the **three components** of a VM architecture and explain, in one sentence each, what would go wrong if the **isolation** between two guest operating systems failed.
