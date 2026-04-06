# Question: OpenGL rendering pipeline
**Paper**: P3
**Module**: Introduction to Graphics
**Topic ID**: gfx_opengl_pipeline
**Date**: 2026-04-04 12:31
**Score**: 0.55

## Question
(a) In the OpenGL rendering pipeline, what is the difference between a vertex shader and a fragment shader in terms of (i) what data each receives as input, and (ii) what each outputs?

(b) Explain the difference between a vertex attribute and a uniform variable. Give one concrete example of data you would pass as each, and explain why that choice is appropriate.

(c) Suppose you render a triangle and the Z-buffer is enabled. Another triangle is rendered afterwards that partially overlaps the first. Describe step-by-step what the Z-buffer algorithm does for a fragment that falls in the overlapping region. What happens if you disable depth testing but keep rendering both triangles?

## Student Answer
a) A vertex shader takes in vertex coordinates in object space, then applies the model-view-perspective linear transformations on these points. To do this, it must also take in object position, object scale/rotation, and camera position.
Vertex shader also transforms normals.

A fragment shader is responsible for colouring the specific fragment at each pixel on the output screen. The fragment shader. This takes in uv-texture coordinates, light source data (positions + intensities of light sources), camera position, fragment normal, vertex position.

b) A vertex attribute is a value specific to the given vertex currently being processed, while a uniform attribute is constant across all vertices.
E.g. vertex position is a vertex attribute, as every vertex has a different position, while camera position is a uniform attribute, as the camera's position is constant independent of the vertex we are processing.

c) The Z-buffer is responsible for determinig which fragments are closest to the camera, and hence should be rendered 'on top' of other fragments for the same pixel.

When a fragment falls in the overlapping region, the Z-buffer computes the distance from the camera to the fragment. If this value is less than the value stored for the previous fragment in the Z-buffer, then we overwrite with the new value. We render the closest fragment to the camera.

If you disabled depth testing but continued rendering both fragments then you would unnecessarily waste processor bandwidth in rendering the further fragment as the closer fragment will just overlap it (assuming fragments are fully opaque).

## Model Answer
(a) A **vertex shader** receives per-vertex attributes (position, normal, texture coordinates, colour) and uniform variables (model/view/projection matrices, light positions). It outputs clip-space vertex positions (gl_Position) and any varying variables (e.g., transformed normals, texture coords) that will be interpolated across the triangle during rasterization. A **fragment shader** receives the interpolated varyings from the rasterizer (not raw vertex data), plus uniforms. It outputs a colour (and optionally a depth value) for that fragment.

(b) A **vertex attribute** varies per vertex (e.g., vertex position, normal, UV coordinate). A **uniform** is constant for the entire draw call (e.g., the model-view-projection matrix, a light position, a texture sampler). You'd pass vertex position as an attribute because each vertex has a different position; you'd pass the MVP matrix as a uniform because it's the same transformation applied to every vertex in the draw call.

(c) For a fragment in the overlapping region: (1) the rasterizer generates the fragment with an interpolated depth value, (2) this depth is compared against the value currently stored in the Z-buffer for that pixel, (3) if the new fragment is closer (smaller depth), both the colour buffer and Z-buffer are updated; otherwise the fragment is discarded. If depth testing is disabled, every fragment is written to the colour buffer regardless of depth — so whichever triangle is drawn **last** will appear on top in the overlapping region (painter's order), regardless of actual 3D depth.

## Result: PARTIAL

**Score**: 0.55

## Feedback
**Part (a):** You correctly identified that vertex shaders handle geometric transformations and fragment shaders handle colouring. However, you missed key specifics: the vertex shader's primary output is *clip-space positions* (gl_Position) plus *varying* variables that get interpolated during rasterization. The fragment shader does NOT receive raw vertex data — it receives *interpolated varyings* from the rasterizer. This interpolation step between vertex and fragment shaders is a critical part of the pipeline you should understand.

**Part (b):** Excellent. Clear, correct distinction with good examples. Full marks here.

**Part (c):** Your Z-buffer algorithm description is correct — compare depths and keep the closer fragment. However, your answer about disabling depth testing is **wrong**. Without depth testing, fragments are NOT discarded based on depth — every fragment simply overwrites the colour buffer. This means whichever triangle is drawn *last* appears on top in the overlap region, regardless of which is actually closer to the camera. The issue isn't "wasting bandwidth" — it's that you get incorrect rendering where draw order determines visibility instead of actual depth.

**Key topics to review:** Rasterization and varying interpolation; what exactly happens when depth testing is disabled (painter's order).

## Student Questions
**"Do vertices have their own normals? How can a vertex have a normal; and do we interpolate the normals of the faces from the vertex normals making it up — what about curved surfaces?"**
Yes, vertices store normals. For a flat face, all vertices of that face share the same normal (the face normal). For curved surfaces, each vertex stores the *surface normal at that point* on the underlying smooth surface. During rasterization, vertex normals are interpolated across the triangle to produce per-fragment normals — this is called **Phong interpolation** (not to be confused with Phong shading/lighting). This gives the illusion of a smooth curved surface even though the geometry is made of flat triangles. The normals of a face are interpolated *from* the vertex normals, not the other way around.

**"Please walk me through the whole pipeline, including all the random buffers and formats in which objects are stored"**
The OpenGL pipeline: (1) **Vertex specification** — vertex data (positions, normals, UVs) stored in Vertex Buffer Objects (VBOs), indexed by Element Buffer Objects (EBOs), grouped in a Vertex Array Object (VAO). (2) **Vertex shader** — transforms each vertex, outputs clip-space position + varyings. (3) **Primitive assembly** — groups vertices into triangles. (4) **Clipping** — clips primitives to the view frustum. (5) **Rasterization** — converts triangles to fragments, interpolating varyings. (6) **Fragment shader** — computes colour for each fragment. (7) **Per-fragment operations** — depth test (Z-buffer), stencil test, blending. (8) **Framebuffer** — stores the final image; contains colour buffer(s), depth buffer, and optionally stencil buffer.

**"Which formula is used to transform normals such that they remain perpendicular to a surface?"**
Normals are transformed by the **inverse transpose** of the model-view matrix: n' = (M⁻¹)ᵀ · n. This is necessary because non-uniform scaling would otherwise make normals no longer perpendicular to the surface.

**"How are objects stored (array of vertices and then another array to store which vertices make up a face?)?"**
Yes, exactly. A **vertex buffer** stores vertex data (position, normal, UV, etc.) as a flat array. An **index buffer** (Element Buffer Object) stores indices into the vertex buffer to define which vertices form each triangle. This avoids duplicating shared vertices.

**"What is a fragment?"**
A fragment is a *candidate pixel* — it's the data generated by the rasterizer for one pixel of one triangle. It contains interpolated position, depth, normal, texture coordinates, etc. A fragment becomes a pixel only if it passes all per-fragment tests (depth, stencil, etc.). Multiple fragments may compete for the same pixel; the Z-buffer decides which one wins.

**"Explain the Phong shader model, what are the constants k_a, k_d and k_s?"**
The Phong reflection model computes the colour of a surface point as the sum of three components: **Ambient** (k_a · I_a) — constant background illumination, independent of geometry; **Diffuse** (k_d · I · max(0, n·l)) — light scattered equally in all directions from a rough surface, depends on angle between surface normal n and light direction l; **Specular** (k_s · I · max(0, r·v)^α) — shiny highlight, depends on angle between reflection direction r and view direction v, with shininess exponent α. The constants: **k_a** = ambient reflectance coefficient, **k_d** = diffuse reflectance coefficient, **k_s** = specular reflectance coefficient. Each is in [0,1] and can vary per material.

**"What are the different buffers to store not just the z-buffer but also the actual fragment?"**
The framebuffer contains: **Colour buffer** — stores RGBA colour for each pixel (what you see on screen). **Depth buffer (Z-buffer)** — stores depth values for depth testing. **Stencil buffer** — stores integer values for masking/stencil operations (e.g., rendering portals, shadows). You can also create custom **Framebuffer Objects (FBOs)** with multiple colour attachments for techniques like deferred rendering.
