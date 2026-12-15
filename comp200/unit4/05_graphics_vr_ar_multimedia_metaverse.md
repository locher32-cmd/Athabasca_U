# Section 5 – Computer Graphics, Virtual Reality, Augmented Reality, Multimedia, and the Metaverse
*Reading 3, Section 5 (5.1–5.6)*

---
## 1. Stage 1 – Plain-English mental model

**Computer graphics = teaching a computer to paint.** The computer knows only numbers, so a picture starts as *maths describing shapes* (points, lines, curves, surfaces, and how to move, spin or stretch them). Then it must turn those shapes into a grid of coloured dots on your screen.

**Two ways of "taking the photo":**
- **Quick and cheap:** colour in the shapes dot by dot (fast; what games do).
- **Slow and gorgeous:** follow beams of light as they bounce around the room, like a film crew simulating real sunlight (beautiful; used in films).
The light itself is faked with shortcuts (smoothly blending shades across a surface), and surfaces get **"wallpaper"** (textures) and fake bumps so a flat shape looks rough, scratched or deep.

**Video games** must redraw the whole scene **30–60+ times every second**, so everything is a speed-versus-detail trade-off: more triangles = prettier but heavier. A **specialist chip** (graphics chip) with thousands of tiny workers does the dot-colouring in parallel. Artists use *a sculpting program, a texture-painting program, and a rigging/animation program*; a **game engine** is the workshop that bundles everything.

**VR vs. AR (the key contrast):**
- **VR** = a **headset takes over your eyes and ears**: you are *somewhere else*. It tracks your head and hands so the world moves when you do.
- **AR** = you still see the **real room**, and the computer **pastes extra information on top** (a name over a statue, a dinosaur on your table).

**Multimedia** = mixing text, pictures, sound, video and animation in one interactive thing, kept in sync, squashed small enough to send over the internet.

**Metaverse** = a **shared, always-on 3D world** that keeps existing when you log off, where you can carry your avatar and belongings between places, and where everybody can build things.

---
## 2. Stage 2 – Academic translation

### 5.1 Computer graphics
**Definition:** the field that deals with the **generation and manipulation of images and visuals using computing technology**.
**Theoretical foundations**
- **Geometry:** points, vectors, curves (**Bézier, B-splines**), surfaces; transformations: **translation, rotation, scaling**.
- **Rendering:** generating a photorealistic or **non-photorealistic (NPR)** image from a 2D/3D model. Photorealistic pipeline: model → textures → lighting → rendering → post-processing (colour correction, brightness, contrast, blur). Key concepts: **rasterization** (converting shapes to pixels), **ray tracing** (simulating light rays for realism), **radiosity** (surfaces emit/reflect light to compute colour and intensity).
- **Lighting and shading:** **Phong shading** (Bui Tuong Phong, 1973; interpolates surface normals across rasterized polygons), **Gouraud shading** (Henri Gouraud, 1971; computes lighting at triangle corners and interpolates colours; largely obsolete now), **physically based rendering (PBR)**.
- **Texture mapping:** applying surface texture to a 3D model; **bump mapping** (simulates bumps and wrinkles), **displacement mapping** (actually displaces geometry using a height map; allows self-occlusion, self-shadowing, silhouettes), procedural texturing.
**Technology:** **GPU** (accelerates image creation), graphics cards; APIs **OpenGL** (cross-platform 2D/3D), **DirectX** (Microsoft multimedia/game APIs), **Vulkan** (modern, high-efficiency cross-platform); software: **Photoshop, Maya, Blender**.
**Applications:** video games, simulation/training (flight, medical, military), movies/CGI, VR/AR.
**Trends:** real-time ray tracing, machine learning in graphics, **WebGL**, ethical considerations (blurring real vs. virtual).

### 5.2 Video game graphics
- **Real-time rendering:** 3D models (vertices and textures) converted to 2D images at **30–60+ frames per second**.
- **3D modelling:** mathematical representation of a 3D object using **polygons** (more polygons = more detail but more processing).
- **Texturing:** diffuse textures, **normal maps** (simulated detail for lighting), **specular maps** (reflectivity).
- **Lighting/shading:** ambient, point, directional and spot lights; Phong / Blinn-Phong.
- **Animation:** keyframe, skeletal (bones/rigs), procedural/physics-based.
- **Tools:** engines **Unity** (C#, asset store, 2D/3D) and **Unreal Engine** (C++ and **Blueprints**, high fidelity); modelling **Blender, Maya**; texturing **Substance Painter, Photoshop**; animation **3ds Max, MotionBuilder**.

### 5.3 Virtual reality
**VR** = simulated environments users interact with as if real, experienced mainly through two senses: **sight and sound**. Concepts: **immersion**, **virtual environment**, **interactivity**. Core technologies: **head-mounted displays (HMDs)** (Oculus Rift, HTC Vive, PlayStation VR), **tracking systems** (external sensors or inside-out cameras), **input devices** (controllers, gloves, treadmills), **spatial audio**. Tools: Unity 3D, Unreal, Google VR SDK, SteamVR.
**Application – medical training:** simulated environments (Osso VR, Surgical Theater), VR hardware, **haptic feedback** (Phantom Omni), analytics. Benefits: **safety, accessibility, cost-effectiveness**. Challenges: high cost, physical side effects (motion sickness, eye strain), technical limits on tactile fidelity.

### 5.4 Augmented reality
**AR** = superimposes computer-generated enhancements on existing reality, interacting in real time. Concepts: **overlaying**, **tracking and sensing** (cameras, sensors, GPS), **real-time interaction**. Hardware: AR glasses/headsets (**HoloLens**, Google Glass), mobile devices, cameras/sensors. Software: **ARKit** (Apple), **ARCore** (Google: motion tracking, environmental understanding, light estimation), **Vuforia** (computer vision for image/object targets). Education uses: interactive materials, lab simulations, field trips/historical reconstructions (Google Expeditions, Zappar).
**AR vs. VR:** AR enhances the real world, lighter and less immersive; VR is fully immersive, isolates the user, needs an eye-covering headset (often with headphones).

### 5.5 Multimedia
**Multimedia** = integrated, interactive representation of text, graphics, video, animation and sound in digital form. Concepts: **integration, interactivity, digital encoding, compression, synchronisation**. Standards: audio **MP3, AAC**; video **MPEG-4, H.264**; animation (Flash historically, **HTML5**); streaming protocols **RTSP, HLS**. Tools: Adobe Creative Suite, Final Cut Pro, Avid Media Composer, Blender, Unity. Education: Adobe Captivate, Articulate Storyline, Camtasia, OBS Studio. Benefits: enhanced learning, accessibility, interactivity. Challenges: resource-intensive, technological barriers, maintenance.

### 5.6 Metaverse
**Metaverse** = a collective virtual shared space from the convergence of virtually enhanced physical reality and persistent virtual spaces (all virtual worlds + AR + the Internet).
**Five concepts:** **immersiveness, persistence, interoperability, scalability, user-generated content.**
**Core technologies:** VR/AR; **blockchain and cryptocurrencies** (decentralised economy, ownership); **AI** (NPCs, moderation, personalisation); **3D reconstruction**; **edge and cloud**.
**Education:** Mozilla Hubs, AltspaceVR, Roblox, Minecraft Education. Benefits: engagement/retention, accessibility, collaboration. Challenges: access/inequality, **content moderation and safety**, technical complexity.

### Vocabulary Bridge
| Plain-English | Formal term |
|---|---|
| Maths for shapes, moving/spinning/stretching them | **Geometry; translation, rotation, scaling** |
| Colour in the shapes dot by dot | **Rasterization** |
| Follow light beams bouncing | **Ray tracing** |
| Surfaces glowing/reflecting onto each other | **Radiosity** |
| Smoothly blend shades | **Phong / Gouraud shading** |
| Wallpaper on shapes | **Texture mapping** |
| Fake bumps vs. real bumps | **Bump mapping vs. displacement mapping** |
| Graphics specialist chip | **GPU** |
| Redraw 30–60 times a second | **Real-time rendering (fps)** |
| Workshop bundling all tools | **Game engine** |
| Takes over your eyes/ears | **Virtual reality (immersion, HMD)** |
| Pastes info on the real world | **Augmented reality (overlaying)** |
| Squash files small | **Compression (MP3, AAC, MPEG-4, H.264)** |
| Keep sound and picture together | **Synchronisation** |
| Always-on shared 3D world | **Metaverse (persistence, interoperability)** |
| Carry avatar and items between worlds | **Interoperability** |

### Python snippet (the geometry of graphics: transformations + rasterisation idea)
```python
import math

point = (2.0, 1.0)                          # a 2D vertex (x, y)

def translate(p, dx, dy):                   # TRANSLATION: slide the point
    return (p[0] + dx, p[1] + dy)

def scale(p, sx, sy):                       # SCALING: stretch/shrink about the origin
    return (p[0] * sx, p[1] * sy)

def rotate(p, degrees):                     # ROTATION about the origin
    a = math.radians(degrees)
    return (p[0]*math.cos(a) - p[1]*math.sin(a),
            p[0]*math.sin(a) + p[1]*math.cos(a))

print(translate(point, 3, 0), scale(point, 2, 2), rotate(point, 90))

# RASTERIZATION in miniature: turn a shape (a circle) into a grid of pixels
for y in range(-5, 6):
    print("".join("#" if x*x + y*y <= 25 else "." for x in range(-10, 11)))
```

---
## 3. What to remember
- **Computer graphics** definition; **3 rendering concepts:** rasterization, ray tracing, radiosity.
- **Transformations:** translation, rotation, scaling.
- **Shading:** Phong (Phong, 1973), Gouraud (Gouraud, 1971), PBR. **Bump vs. displacement mapping.**
- **APIs:** OpenGL, DirectX, Vulkan. **Tools:** Photoshop, Maya, Blender. **Engines:** Unity (C#), Unreal (C++/Blueprints).
- **Real-time rendering = 30–60+ fps.**
- **VR:** sight and sound; immersion, virtual environment, interactivity; HMD, tracking, input devices, spatial audio; medical training benefits (safety, accessibility, cost) and challenges (cost, motion sickness, tactile limits).
- **AR:** overlaying, tracking/sensing, real-time interaction; ARKit, ARCore, HoloLens, Vuforia.
- **AR vs. VR** contrast.
- **Multimedia:** integration, interactivity, digital encoding, compression, synchronisation; MP3, AAC, MPEG-4, H.264, RTSP, HLS.
- **Metaverse: immersiveness, persistence, interoperability, scalability, user-generated content**; tech: VR/AR, blockchain, AI, 3D reconstruction, edge/cloud.

## 4. Exam pitfalls
- **AR adds to reality; VR replaces it.** State this explicitly in any comparison.
- Don't call rasterization "ray tracing." Rasterization → pixels from shapes (fast); ray tracing → simulates light (realistic, heavier; now feasible in real time on modern GPUs).
- Gouraud is *older* and largely obsolete; Phong is the interpolation of surface normals.
- Bump mapping *simulates* (fakes) bumps; displacement mapping *moves actual geometry*.
- The metaverse is not just VR; it requires **persistence and interoperability**.
- Name an example for each tool category; "Unity" alone isn't enough, state what it's used for.
- VR is experienced mainly through **two** of five senses (sight and sound) as stated in the reading.

## 5. Connections
- **← Section 1:** GPUs, graphics drivers, integrated graphics sharing RAM.
- **← Section 2:** edge/cloud support the metaverse; WebGL.
- **→ Section 7:** ML in graphics; GPUs for deep learning; AI in the metaverse (NPCs).
- **→ Section 6:** AR/VR product visualisation, blockchain for ownership.
- **→ Section 8:** ethical issues of manipulated visuals, content moderation, inequality of access.

## 6. Practice questions (UNGRADED PRACTICE – my own wording)
**Structure:** define → components with example → comparison/limitations → conclusion.

**Q1. Compare virtual reality and augmented reality.**
*Model answer.* VR creates a fully simulated environment experienced mainly through sight and sound, usually with an HMD that covers the eyes, tracking, controllers and spatial audio; it isolates the user from the real world and is used in gaming, simulation and medical training. AR superimposes digital content (text, images, video) on the real environment in real time using cameras, sensors and GPS on phones, tablets or glasses (ARKit, ARCore, HoloLens). AR is lighter and less immersive than VR. Conclusion: VR replaces reality while AR enriches it, and both depend on computer graphics and real-time tracking.

**Q2. Describe the main concepts and technologies of the metaverse.**
*Model answer.* The metaverse is a persistent shared virtual space combining VR, AR and the Internet. Its concepts are immersiveness, persistence, interoperability, scalability and user-generated content. Core technologies: VR/AR, blockchain and cryptocurrency, AI, 3D reconstruction, and edge/cloud computing. Tools include Unity, Unreal, Maya, Blender, ARCore/ARKit. In education it improves engagement and collaboration but raises inequality, moderation and complexity challenges. Conclusion: it is promising but needs technical and ethical safeguards.

**Q3. Explain how a 3D scene becomes an image.** Walk through model → texture → lighting → rendering (rasterization or ray tracing) → post-processing, and say why GPUs and 30–60 fps matter in games.

## 7. Active-recall question
*Without looking:* In one or two sentences each, explain the difference between **rasterization** and **ray tracing**, and say which one a fast-paced video game has traditionally relied on and why.
