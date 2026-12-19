/* Cinematic Physical Three.js Scrollytelling Engine — Editorial Ivory Studio
 *
 * Chapters driven continuously by scroll progress & interactive physics controls:
 *   0: Opening Hero — Suspended porcelain-and-glass neural architecture
 *   1: Synapses & Impulses — Token prisms firing curved action potentials through neurons
 *   2: 36-Layer Residual Stream — Architectural cross-section of Qwen3-8B
 *   3: Prompt Memory Bottleneck — Heavy cobalt instruction blocks piling before Layer 0
 *   4: Contrastive Extraction — Dual streams (h_with vs h_without) subtracting into one copper vector
 *   5: Interactive 3D Vector-Field Sandbox — Full-stage 3D streamlines + 100-arrow force lattice
 *   6: Calm Architectural Backdrop — Soft studio recess behind empirical findings & live replay
 */

export function initCinematicScene(THREE) {
  const container = document.getElementById("webgl-stage");
  if (!container) return createNoopController();

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({
      antialias: true,
      alpha: false,
      powerPreference: "high-performance",
    });
  } catch (err) {
    console.warn("WebGL unavailable:", err);
    return createNoopController();
  }

  const IVORY_HEX = 0xf5f3ee;
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.06;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(IVORY_HEX);
  scene.fog = new THREE.FogExp2(IVORY_HEX, 0.0145);

  // Procedural softbox studio environment for physical glass & ceramic specular reflections
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envScene = new THREE.Scene();
  envScene.background = new THREE.Color(0xf7f5f0);
  const softboxMat1 = new THREE.MeshBasicMaterial({ color: 0xffffff });
  const softboxMat2 = new THREE.MeshBasicMaterial({ color: 0xffe8d6 });
  const softboxMat3 = new THREE.MeshBasicMaterial({ color: 0xdbeafe });
  const sb1 = new THREE.Mesh(new THREE.PlaneGeometry(16, 10), softboxMat1);
  sb1.position.set(0, 10, 4);
  sb1.rotation.x = Math.PI / 2;
  const sb2 = new THREE.Mesh(new THREE.PlaneGeometry(10, 10), softboxMat2);
  sb2.position.set(12, 3, 4);
  sb2.rotation.y = -Math.PI / 2;
  const sb3 = new THREE.Mesh(new THREE.PlaneGeometry(10, 10), softboxMat3);
  sb3.position.set(-12, 2, -4);
  sb3.rotation.y = Math.PI / 2;
  envScene.add(sb1, sb2, sb3);
  scene.environment = pmrem.fromScene(envScene, 0.04).texture;
  pmrem.dispose();

  // Three-point architectural studio lighting
  scene.add(new THREE.HemisphereLight(0xffffff, 0xe2ddd3, 1.15));
  const keyLight = new THREE.DirectionalLight(0xfff9f0, 1.55);
  keyLight.position.set(12, 16, 14);
  scene.add(keyLight);
  const fillLight = new THREE.DirectionalLight(0xdbeafe, 0.65);
  fillLight.position.set(-14, 6, 8);
  scene.add(fillLight);
  const rimLight = new THREE.DirectionalLight(0xffdec4, 0.9);
  rimLight.position.set(0, -8, -14);
  scene.add(rimLight);

  const camera = new THREE.PerspectiveCamera(
    38,
    window.innerWidth / window.innerHeight,
    0.1,
    180
  );
  camera.position.set(0, 2.2, 21);

  // Palette (Mineral Pigments on Editorial Ivory)
  const COL = {
    ink: new THREE.Color(0x1f2430),
    slate: new THREE.Color(0x646c7c),
    porcelain: new THREE.Color(0xfcfbf8),
    cobalt: new THREE.Color(0x1d4ed8),
    cobaltSoft: new THREE.Color(0x6085e8),
    copper: new THREE.Color(0xc9522b),
    copperBright: new THREE.Color(0xe57348),
    emerald: new THREE.Color(0x1e7a5f),
    crimson: new THREE.Color(0xb83b4a),
  };

  // Root world shifted slightly right during text chapters so editorial prose breathes cleanly on the left
  const world = new THREE.Group();
  scene.add(world);

  // =========================================================================
  // SUBSYSTEM A: SYNAPTIC NEURAL NETWORK (Chapters 0 & 1)
  // 140 physical porcelain neurons + 240 curved Bezier axons + 240 live impulses
  // =========================================================================
  const synapseGroup = new THREE.Group();
  world.add(synapseGroup);

  const SYN_COLS = 5;
  const SYN_PER_COL = 28;
  const NEURON_COUNT = SYN_COLS * SYN_PER_COL;
  const neuronPositions = [];
  const neuronColIdx = [];
  const neuronPulseEnergy = new Float32Array(NEURON_COUNT);

  // Deterministic pseudo-random generator for clean, art-directed neuron layout
  let rngState = 1337;
  const rand = () => {
    rngState = (rngState * 1664525 + 1013904223) >>> 0;
    return rngState / 4294967296;
  };

  for (let c = 0; c < SYN_COLS; c++) {
    const x = (c - (SYN_COLS - 1) / 2) * 3.1;
    for (let i = 0; i < SYN_PER_COL; i++) {
      // Golden-angle disc distribution per column
      const r = 0.55 + Math.sqrt((i + 0.5) / SYN_PER_COL) * 3.15;
      const theta = i * 2.399963 + c * 0.7;
      const y = Math.cos(theta) * r;
      const z = Math.sin(theta) * r;
      neuronPositions.push(new THREE.Vector3(x + (rand() - 0.5) * 0.35, y, z));
      neuronColIdx.push(c);
    }
  }

  const neuronGeo = new THREE.SphereGeometry(0.16, 22, 22);
  const neuronMat = new THREE.MeshPhysicalMaterial({
    color: 0xffffff,
    roughness: 0.22,
    metalness: 0.04,
    clearcoat: 0.9,
    clearcoatRoughness: 0.14,
  });
  const neuronMesh = new THREE.InstancedMesh(neuronGeo, neuronMat, NEURON_COUNT);
  synapseGroup.add(neuronMesh);

  // Build 240 curved synaptic axons between adjacent columns
  const axonCurves = [];
  const axonTargets = [];
  const axonLinePositions = [];
  const AXON_SEGMENTS = 14;

  for (let c = 0; c < SYN_COLS - 1; c++) {
    for (let k = 0; k < 60; k++) {
      const aIdx = c * SYN_PER_COL + Math.floor(rand() * SYN_PER_COL);
      // Connect preferentially to nearby neurons in the next column for clean organic flow
      let bestB = (c + 1) * SYN_PER_COL + Math.floor(rand() * SYN_PER_COL);
      let bestDist = Infinity;
      for (let t = 0; t < 4; t++) {
        const cand = (c + 1) * SYN_PER_COL + Math.floor(rand() * SYN_PER_COL);
        const d = neuronPositions[aIdx].distanceTo(neuronPositions[cand]);
        if (d < bestDist) {
          bestDist = d;
          bestB = cand;
        }
      }
      const p0 = neuronPositions[aIdx];
      const p2 = neuronPositions[bestB];
      const mid = p0.clone().lerp(p2, 0.5);
      mid.y += (rand() - 0.5) * 1.1;
      mid.z += (rand() - 0.5) * 1.1;
      const curve = new THREE.QuadraticBezierCurve3(p0, mid, p2);
      axonCurves.push({ curve, phase: rand(), speed: 0.26 + rand() * 0.22 });
      axonTargets.push(bestB);

      const pts = curve.getPoints(AXON_SEGMENTS);
      for (let s = 0; s < AXON_SEGMENTS; s++) {
        axonLinePositions.push(
          pts[s].x, pts[s].y, pts[s].z,
          pts[s + 1].x, pts[s + 1].y, pts[s + 1].z
        );
      }
    }
  }

  const axonLineGeo = new THREE.BufferGeometry();
  axonLineGeo.setAttribute(
    "position",
    new THREE.Float32BufferAttribute(axonLinePositions, 3)
  );
  const axonLineMat = new THREE.LineBasicMaterial({
    color: 0x9aa3b2,
    transparent: true,
    opacity: 0.26,
  });
  synapseGroup.add(new THREE.LineSegments(axonLineGeo, axonLineMat));

  // Action-potential impulse spheres gliding smoothly along curved axons
  const impulseGeo = new THREE.SphereGeometry(0.068, 12, 12);
  const impulseMat = new THREE.MeshPhysicalMaterial({
    color: 0xc9522b,
    emissive: 0xc9522b,
    emissiveIntensity: 0.45,
    roughness: 0.15,
    clearcoat: 1.0,
  });
  const impulseMesh = new THREE.InstancedMesh(impulseGeo, impulseMat, axonCurves.length);
  synapseGroup.add(impulseMesh);

  // 4 Physical Input Token Prisms ("How" / "does" / "DNS" / "work?") entering from the left
  const tokenPrisms = [];
  const tokenGeo = new THREE.BoxGeometry(0.68, 0.68, 0.68);
  const tokenMat = new THREE.MeshPhysicalMaterial({
    color: 0xffffff,
    roughness: 0.14,
    metalness: 0.05,
    transmission: 0.55,
    thickness: 0.9,
    ior: 1.45,
    clearcoat: 1.0,
  });
  for (let i = 0; i < 4; i++) {
    const mesh = new THREE.Mesh(tokenGeo, tokenMat);
    mesh.position.set(-9.4, (1.5 - i) * 1.15, (i % 2 === 0 ? 0.35 : -0.35));
    const edge = new THREE.LineSegments(
      new THREE.EdgesGeometry(tokenGeo),
      new THREE.LineBasicMaterial({ color: 0x334155, transparent: true, opacity: 0.4 })
    );
    mesh.add(edge);
    synapseGroup.add(mesh);
    tokenPrisms.push(mesh);
  }

  // =========================================================================
  // SUBSYSTEM B: 36-LAYER ARCHITECTURAL TRANSFORMER + RESIDUAL STREAM (Ch 2-6)
  // =========================================================================
  const transformerGroup = new THREE.Group();
  transformerGroup.visible = false;
  world.add(transformerGroup);

  const NUM_LAYERS = 36;
  const SPAN = 21.6;
  const layerMeshes = [];
  const layerEdgeMats = [];

  // Thin architectural frosted glass discs representing Layers 0..35
  const plateGeo = new THREE.CylinderGeometry(2.65, 2.65, 0.05, 56);
  plateGeo.rotateZ(Math.PI / 2);
  const rimGeo = new THREE.TorusGeometry(2.65, 0.028, 12, 72);
  rimGeo.rotateY(Math.PI / 2);

  for (let i = 0; i < NUM_LAYERS; i++) {
    const t = i / (NUM_LAYERS - 1);
    const x = (t - 0.5) * SPAN;

    const plateMat = new THREE.MeshPhysicalMaterial({
      color: 0xffffff,
      roughness: 0.25,
      metalness: 0.02,
      transparent: true,
      opacity: 0.16,
      clearcoat: 0.8,
      depthWrite: false,
    });
    const rimMat = new THREE.MeshStandardMaterial({
      color: 0x9ca3af,
      roughness: 0.38,
      metalness: 0.15,
      transparent: true,
      opacity: 0.45,
    });

    const grp = new THREE.Group();
    grp.position.set(x, 0, 0);
    const scale = 0.88 + 0.18 * Math.sin(t * Math.PI);
    grp.scale.setScalar(scale);

    const plate = new THREE.Mesh(plateGeo, plateMat);
    const rim = new THREE.Mesh(rimGeo, rimMat);
    grp.add(plate, rim);
    transformerGroup.add(grp);
    layerMeshes.push({ grp, plateMat, rimMat, index: i, baseX: x, baseScale: scale });
    layerEdgeMats.push(rimMat);
  }

  // Heavy Cobalt Prompt-Memory Instruction Blocks (Chapter 3)
  const promptBlockGroup = new THREE.Group();
  transformerGroup.add(promptBlockGroup);
  const pBlockGeo = new THREE.BoxGeometry(0.56, 0.56, 0.56);
  const pBlockMat = new THREE.MeshPhysicalMaterial({
    color: 0x1d4ed8,
    roughness: 0.22,
    metalness: 0.08,
    clearcoat: 0.85,
    transparent: true,
    opacity: 0.0,
  });
  const promptBlocks = [];
  for (let i = 0; i < 18; i++) {
    const col = Math.floor(i / 6);
    const row = (i % 6) - 2.5;
    const m = new THREE.Mesh(pBlockGeo, pBlockMat);
    m.position.set(-SPAN / 2 - 1.5 - col * 0.86, row * 0.78, ((i % 3) - 1) * 0.65);
    promptBlockGroup.add(m);
    promptBlocks.push(m);
  }

  // 24 Dynamic 3D Physics Streamlines (smooth ribbons bending under force fields!)
  const STREAM_COUNT = 24;
  const STREAM_PTS = 72;
  const streamlines = [];

  for (let s = 0; s < STREAM_COUNT; s++) {
    const angle = (s / STREAM_COUNT) * Math.PI * 2;
    const radius = 0.42 + (s % 3) * 0.48;
    const positions = new Float32Array(STREAM_PTS * 3);
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
    const mat = new THREE.LineBasicMaterial({
      color: s % 2 === 0 ? 0x262c3a : 0x525b6e,
      transparent: true,
      opacity: 0.58,
    });
    const line = new THREE.Line(geo, mat);
    transformerGroup.add(line);
    streamlines.push({
      line,
      geo,
      mat,
      angle,
      radius,
      branch: s < STREAM_COUNT / 2 ? 1 : -1, // upper (h_with) vs lower (h_without) in Chapter 4
      lane: s % 3, // 3 structured lanes
    });
  }

  // 1,600 Physical Flow Beads riding smoothly along the Residual Stream streamlines
  const BEAD_COUNT = 720;
  const beadGeo = new THREE.SphereGeometry(0.062, 10, 10);
  const beadMat = new THREE.MeshPhysicalMaterial({
    color: 0xffffff,
    roughness: 0.2,
    metalness: 0.08,
    clearcoat: 0.9,
  });
  const beadMesh = new THREE.InstancedMesh(beadGeo, beadMat, BEAD_COUNT);
  const beadMeta = [];
  for (let i = 0; i < BEAD_COUNT; i++) {
    beadMeta.push({
      streamIdx: i % STREAM_COUNT,
      phase: rand(),
      speed: 0.11 + rand() * 0.08,
      scale: 0.75 + rand() * 0.55,
    });
  }
  transformerGroup.add(beadMesh);

  // Extracted Copper Difference Vector Arrow (Chapters 4 & 5)
  const diffVectorGroup = new THREE.Group();
  transformerGroup.add(diffVectorGroup);
  const vecShaftMat = new THREE.MeshPhysicalMaterial({
    color: 0xc9522b,
    emissive: 0xc9522b,
    emissiveIntensity: 0.2,
    roughness: 0.18,
    metalness: 0.25,
    clearcoat: 1.0,
    transparent: true,
    opacity: 0.0,
  });
  const mainShaft = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.075, 2.75, 20), vecShaftMat);
  mainShaft.position.y = 1.38;
  const mainHead = new THREE.Mesh(new THREE.ConeGeometry(0.24, 0.62, 24), vecShaftMat);
  mainHead.position.y = 3.0;
  diffVectorGroup.add(mainShaft, mainHead);

  // Secondary Crimson Vector Arrow at Layer 24 (for Multi-Vector Interference)
  const secondVectorGroup = new THREE.Group();
  transformerGroup.add(secondVectorGroup);
  const vec2Mat = new THREE.MeshPhysicalMaterial({
    color: 0xb83b4a,
    emissive: 0xb83b4a,
    emissiveIntensity: 0.2,
    roughness: 0.2,
    metalness: 0.2,
    clearcoat: 1.0,
    transparent: true,
    opacity: 0.0,
  });
  const shaft2 = new THREE.Mesh(new THREE.CylinderGeometry(0.068, 0.068, 2.55, 18), vec2Mat);
  shaft2.position.y = 1.28;
  const head2 = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.56, 22), vec2Mat);
  head2.position.y = 2.78;
  secondVectorGroup.add(shaft2, head2);
  secondVectorGroup.rotation.set(0.75, 0.2, -1.05);

  // =========================================================================
  // SUBSYSTEM C: 3D VECTOR FORCE FIELD LATTICE (Chapter 5 Physics Sandbox)
  // 100 physical 3D field arrows showing how alpha*v bends activation space
  // =========================================================================
  const fieldGroup = new THREE.Group();
  transformerGroup.add(fieldGroup);

  const FIELD_X = 5;
  const FIELD_Y = 5;
  const FIELD_Z = 4;
  const FIELD_COUNT = FIELD_X * FIELD_Y * FIELD_Z;
  const fieldGeo = new THREE.ConeGeometry(0.065, 0.38, 12);
  fieldGeo.translate(0, 0.19, 0);
  const fieldMat = new THREE.MeshPhysicalMaterial({
    color: 0xc9522b,
    roughness: 0.28,
    metalness: 0.12,
    clearcoat: 0.7,
    transparent: true,
    opacity: 0.0,
  });
  const fieldMesh = new THREE.InstancedMesh(fieldGeo, fieldMat, FIELD_COUNT);
  fieldGroup.add(fieldMesh);

  const fieldCoords = [];
  for (let ix = 0; ix < FIELD_X; ix++) {
    for (let iy = 0; iy < FIELD_Y; iy++) {
      for (let iz = 0; iz < FIELD_Z; iz++) {
        fieldCoords.push(
          new THREE.Vector3(
            (ix - 2) * 1.15,
            (iy - 2) * 1.12,
            (iz - 1.5) * 1.15
          )
        );
      }
    }
  }

  // =========================================================================
  // CHAPTER STATE & INTERACTIVE PHYSICS CONTROLS
  // =========================================================================
  const state = {
    chapter: 0, // 0..6
    sandboxPref: "concise", // concise | structured | expand_acronyms | combine
    sandboxLayer: 22, // 16 | 20 | 22 | 24
    sandboxAlpha: 1.5, // 0.0 .. 2.0
    extractSubtracted: false,
  };

  // Camera presets framed so both the intervention layer AND the deflected right-side output stream stay fully visible
  const CAM_PRESETS = {
    0: { pos: [0.0, 1.8, 19.4], look: [0.0, 0.3, 0.0], shiftX: 2.6, shiftY: -1.15 },
    1: { pos: [-0.6, 1.1, 17.0], look: [-0.2, 0.0, 0.0], shiftX: 4.4, shiftY: 0.0 },
    2: { pos: [0.6, 2.4, 24.8], look: [0.6, 0.0, 0.0], shiftX: 3.2, shiftY: 0.0 },
    3: { pos: [-1.5, 2.3, 20.5], look: [-2.0, 0.0, 0.0], shiftX: 9.0, shiftY: 0.0 },
    4: { pos: [2.2, 2.1, 20.5], look: [2.0, 0.0, 0.0], shiftX: 2.4, shiftY: 0.0 },
    5: { pos: [3.6, 1.4, 17.8], look: [3.0, 0.35, 0.0], shiftX: 1.6, shiftY: -0.25 },
    6: { pos: [0.0, 5.2, 26.5], look: [0.0, -0.5, 0.0], shiftX: 0.0, shiftY: 0.0 },
  };

  // Gentle pointer parallax + drag orbit
  let mouseX = 0;
  let mouseY = 0;
  let dragOrbitY = 0;
  let dragOrbitX = 0;
  let isDragging = false;
  let prevX = 0;
  let prevY = 0;

  container.addEventListener("pointerdown", (e) => {
    isDragging = true;
    prevX = e.clientX;
    prevY = e.clientY;
  });
  window.addEventListener("pointerup", () => {
    isDragging = false;
  });
  window.addEventListener("pointermove", (e) => {
    mouseX = (e.clientX / window.innerWidth - 0.5) * 2;
    mouseY = (e.clientY / window.innerHeight - 0.5) * 2;
    if (isDragging) {
      dragOrbitY += (e.clientX - prevX) * 0.004;
      dragOrbitX = Math.max(-0.45, Math.min(0.45, dragOrbitX + (e.clientY - prevY) * 0.003));
      prevX = e.clientX;
      prevY = e.clientY;
    }
  });

  window.addEventListener("resize", () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
  });

  // Reusable scratch objects to keep 60fps GC-free
  const dummy = new THREE.Object3D();
  const tmpColor = new THREE.Color();
  const tmpVec = new THREE.Vector3();
  const curLook = new THREE.Vector3(0, 0, 0);
  const targetLook = new THREE.Vector3(0, 0, 0);
  const targetCam = new THREE.Vector3(0.5, 2.0, 17.5);
  const upAxis = new THREE.Vector3(0, 1, 0);

  let curSynapseOpacity = 1.0;
  let curTransformerOpacity = 0.0;
  let curPromptAlpha = 0.0;
  let curSplitAmount = 0.0;
  let curDiffVecAlpha = 0.0;
  let curFieldAlpha = 0.0;
  let curSteerAlpha = 0.0;
  let curInterference = 0.0;
  let curStructuredMode = 0.0;
  let curDiffuseMode = 0.0;

  const smoothstep = (e0, e1, x) => {
    const t = Math.max(0, Math.min(1, (x - e0) / (e1 - e0)));
    return t * t * (3 - 2 * t);
  };
  const lerp = (a, b, t) => a + (b - a) * t;

  // Compute physical 3D position along a streamline at progress u in [0, 1]
  function evalStreamPoint(stream, u, time, outVec) {
    const x = (u - 0.5) * SPAN;
    const twist = stream.angle + u * 2.8 + time * 0.25;
    let r = stream.radius * (0.9 + 0.16 * Math.sin(u * Math.PI));

    // Chapter 4 contrastive split: upper stream (h_with) vs lower stream (h_without)
    const splitOffset = curSplitAmount * stream.branch * 2.2 * Math.sin(u * Math.PI);

    // Intervention layer center normalized to [0, 1]
    const layerU = state.sandboxLayer / (NUM_LAYERS - 1);
    const bend = smoothstep(layerU - 0.09, layerU + 0.11, u);

    // Concise laminar convergence (focused upward copper curve)
    const focusShrink = 1.0 - bend * curSteerAlpha * (1.0 - curStructuredMode) * (1.0 - curInterference) * 0.42;
    r *= Math.max(0.28, focusShrink);

    let y = Math.sin(twist) * r + splitOffset;
    let z = Math.cos(twist) * r;

    // Directional laminar shift from alpha * v
    const steerMag = bend * curSteerAlpha * (1.0 - curDiffuseMode * 0.65);
    y += steerMag * 2.15;
    z += steerMag * 0.55;

    // Structured preference separates streamlines into 3 crisp parallel bands (bullet points)
    if (curStructuredMode > 0.01) {
      const targetLaneY = (stream.lane - 1) * 1.45 + 0.6;
      y = lerp(y, targetLaneY + Math.sin(twist) * 0.16, bend * curStructuredMode * Math.min(1, curSteerAlpha));
    }

    // Acronyms lexical weakness: slight disorganized wobble instead of crisp convergence
    if (curDiffuseMode > 0.01) {
      y += Math.sin(u * 14.0 + stream.angle * 3.0 + time * 1.4) * bend * curDiffuseMode * 0.45;
      z += Math.cos(u * 12.0 + stream.angle * 2.0 - time * 1.2) * bend * curDiffuseMode * 0.45;
    }

    // Multi-vector interference (L22 + L24): strong helical vortex turbulence
    if (curInterference > 0.01) {
      const turb = smoothstep(0.56, 0.78, u) * curInterference;
      const vortexAngle = u * 22.0 + stream.angle * 4.0 + time * 3.4;
      y += Math.sin(vortexAngle) * turb * 1.75;
      z += Math.cos(vortexAngle * 1.15) * turb * 1.85;
    }

    outVec.set(x, y, z);
    return outVec;
  }

  const clock = new THREE.Clock();

  function animate() {
    requestAnimationFrame(animate);
    const dt = Math.min(clock.getDelta(), 0.05);
    const time = clock.elapsedTime;
    const smooth = 1.0 - Math.exp(-dt * 4.2);

    const ch = state.chapter;
    const preset = CAM_PRESETS[ch] || CAM_PRESETS[0];

    // Smooth chapter target transitions
    const showSynapses = ch <= 1;
    const showTransformer = ch >= 2;

    curSynapseOpacity = lerp(curSynapseOpacity, showSynapses ? 1.0 : 0.0, smooth);
    curTransformerOpacity = lerp(curTransformerOpacity, showTransformer ? 1.0 : 0.0, smooth);

    synapseGroup.visible = curSynapseOpacity > 0.02;
    transformerGroup.visible = curTransformerOpacity > 0.02;

    // Target physics parameters by chapter
    const tgtPrompt = ch === 3 ? 0.92 : 0.0;
    const tgtSplit = ch === 4 ? (state.extractSubtracted ? 0.0 : 1.0) : 0.0;
    const tgtDiffVec =
      ch === 4
        ? state.extractSubtracted
          ? 1.0
          : 0.25
        : ch === 5 && state.sandboxAlpha > 0.05
        ? 0.92
        : 0.0;
    const tgtField = ch === 5 ? 0.88 : 0.0;
    const tgtSteer =
      ch === 5
        ? state.sandboxAlpha * 0.72
        : ch === 4 && state.extractSubtracted
        ? 0.95
        : ch === 6
        ? 0.65
        : 0.0;
    const tgtInterf = ch === 5 && state.sandboxPref === "combine" ? Math.min(1, state.sandboxAlpha * 0.85) : 0.0;
    const tgtStruct = ch === 5 && state.sandboxPref === "structured" ? 1.0 : 0.0;
    const tgtDiffuse = ch === 5 && state.sandboxPref === "expand_acronyms" ? 1.0 : 0.0;

    curPromptAlpha = lerp(curPromptAlpha, tgtPrompt, smooth);
    curSplitAmount = lerp(curSplitAmount, tgtSplit, smooth);
    curDiffVecAlpha = lerp(curDiffVecAlpha, tgtDiffVec, smooth);
    curFieldAlpha = lerp(curFieldAlpha, tgtField, smooth);
    curSteerAlpha = lerp(curSteerAlpha, tgtSteer, smooth);
    curInterference = lerp(curInterference, tgtInterf, smooth);
    curStructuredMode = lerp(curStructuredMode, tgtStruct, smooth);
    curDiffuseMode = lerp(curDiffuseMode, tgtDiffuse, smooth);

    // ---- Update Subsystem A (Synaptic Network) ----
    if (synapseGroup.visible) {
      synapseGroup.scale.setScalar(0.88 + 0.12 * curSynapseOpacity);
      axonLineMat.opacity = 0.24 * curSynapseOpacity;

      // Decay neuron pulse energy
      for (let i = 0; i < NEURON_COUNT; i++) {
        neuronPulseEnergy[i] = Math.max(0, neuronPulseEnergy[i] - dt * 1.8);
      }

      // Advance action potentials along curved axons
      for (let i = 0; i < axonCurves.length; i++) {
        const ax = axonCurves[i];
        const u = (ax.phase + time * ax.speed) % 1.0;
        ax.curve.getPoint(u, tmpVec);
        dummy.position.copy(tmpVec);
        const s = (0.7 + 0.5 * Math.sin(u * Math.PI)) * curSynapseOpacity;
        dummy.scale.setScalar(s);
        dummy.rotation.set(0, 0, 0);
        dummy.updateMatrix();
        impulseMesh.setMatrixAt(i, dummy.matrix);

        if (u > 0.92) {
          neuronPulseEnergy[axonTargets[i]] = 1.0;
        }
      }
      impulseMesh.instanceMatrix.needsUpdate = true;

      // Update physical ceramic neurons (grow & glow warm copper when excited)
      for (let i = 0; i < NEURON_COUNT; i++) {
        const p = neuronPositions[i];
        const energy = neuronPulseEnergy[i];
        dummy.position.set(
          p.x,
          p.y + Math.sin(time * 0.9 + i * 0.5) * 0.06,
          p.z + Math.cos(time * 0.7 + i * 0.4) * 0.06
        );
        const sc = (1.0 + energy * 0.48) * curSynapseOpacity;
        dummy.scale.setScalar(sc);
        dummy.rotation.set(0, 0, 0);
        dummy.updateMatrix();
        neuronMesh.setMatrixAt(i, dummy.matrix);

        tmpColor.copy(COL.porcelain).lerp(COL.copperBright, energy * 0.85);
        neuronMesh.setColorAt(i, tmpColor);
      }
      neuronMesh.instanceMatrix.needsUpdate = true;
      if (neuronMesh.instanceColor) neuronMesh.instanceColor.needsUpdate = true;

      // Float input token prisms cleanly into the visible right-stage entrance in Chapter 1
      const tokenVis = ch === 1 ? 1.0 : 0.0;
      for (let i = 0; i < tokenPrisms.length; i++) {
        const tp = tokenPrisms[i];
        tp.scale.setScalar(lerp(tp.scale.x, curSynapseOpacity * tokenVis, smooth));
        tp.rotation.x = time * 0.35 + i * 0.5;
        tp.rotation.y = time * 0.48 + i * 0.4;
        tp.position.x = lerp(tp.position.x, -7.8, smooth);
      }
    }

    // ---- Update Subsystem B (36-Layer Transformer & Streamlines) ----
    if (transformerGroup.visible) {
      const activeLayer = ch === 5 ? state.sandboxLayer : ch === 4 ? 22 : -1;
      const secondLayer = ch === 5 && state.sandboxPref === "combine" ? 24 : -1;

      for (let i = 0; i < layerMeshes.length; i++) {
        const L = layerMeshes[i];
        const isPrimary = L.index === activeLayer;
        const isSecond = L.index === secondLayer;
        const isPromptStart = ch === 3 && L.index < 5;

        const targetPlateOp = (isPrimary || isSecond ? 0.34 : isPromptStart ? 0.24 : 0.11) * curTransformerOpacity;
        const targetRimOp = (isPrimary || isSecond ? 0.95 : 0.38) * curTransformerOpacity;
        L.plateMat.opacity = lerp(L.plateMat.opacity, targetPlateOp, smooth);
        L.rimMat.opacity = lerp(L.rimMat.opacity, targetRimOp, smooth);

        const targetRimCol = isSecond
          ? COL.crimson
          : isPrimary
          ? COL.copper
          : isPromptStart
          ? COL.cobalt
          : COL.slate;
        L.rimMat.color.lerp(targetRimCol, smooth);
        L.plateMat.color.lerp(isPrimary ? COL.copperBright : isPromptStart ? COL.cobaltSoft : COL.porcelain, smooth * 0.6);

        const targetScale = L.baseScale * (isPrimary || isSecond ? 1.13 : 1.0);
        L.grp.scale.setScalar(lerp(L.grp.scale.x, targetScale, smooth));
      }

      // Prompt blocks in Chapter 3
      pBlockMat.opacity = curPromptAlpha * curTransformerOpacity * 0.9;
      promptBlockGroup.visible = pBlockMat.opacity > 0.02;
      if (promptBlockGroup.visible) {
        for (let i = 0; i < promptBlocks.length; i++) {
          const b = promptBlocks[i];
          b.rotation.x = time * 0.3 + i * 0.2;
          b.rotation.y = time * 0.4 + i * 0.15;
        }
      }

      // Dynamic 3D Streamlines
      for (let s = 0; s < STREAM_COUNT; s++) {
        const st = streamlines[s];
        const posAttr = st.geo.attributes.position;
        for (let p = 0; p < STREAM_PTS; p++) {
          const u = p / (STREAM_PTS - 1);
          evalStreamPoint(st, u, time, tmpVec);
          posAttr.setXYZ(p, tmpVec.x, tmpVec.y, tmpVec.z);
        }
        posAttr.needsUpdate = true;

        const tgtLineCol =
          curInterference > 0.3
            ? COL.crimson
            : ch === 3
            ? COL.cobalt
            : ch === 4
            ? state.extractSubtracted
              ? COL.copper
              : st.branch > 0
              ? COL.cobalt
              : COL.slate
            : ch === 5 && state.sandboxAlpha > 0.1
            ? state.sandboxPref === "structured"
              ? COL.emerald
              : COL.copper
            : COL.ink;
        st.mat.color.lerp(tgtLineCol, smooth);
        const ch4Fade = ch === 4 && state.extractSubtracted ? 0.24 : 0.46;
        st.mat.opacity = (ch === 6 ? 0.2 : ch4Fade) * curTransformerOpacity;
      }

      // 720 Physical Flow Beads gliding along streamlines
      for (let i = 0; i < BEAD_COUNT; i++) {
        const bm = beadMeta[i];
        const st = streamlines[bm.streamIdx];
        const u = (bm.phase + time * bm.speed) % 1.0;
        evalStreamPoint(st, u, time, tmpVec);
        dummy.position.copy(tmpVec);
        const fade = Math.sin(u * Math.PI);
        dummy.scale.setScalar(bm.scale * fade * curTransformerOpacity * (ch === 6 ? 0.65 : 1.0));
        dummy.rotation.set(0, 0, 0);
        dummy.updateMatrix();
        beadMesh.setMatrixAt(i, dummy.matrix);

        if (ch === 3) {
          tmpColor.copy(COL.cobalt);
        } else if (ch === 4) {
          tmpColor.copy(st.branch > 0 ? COL.cobalt : COL.slate);
        } else if (curInterference > 0.25 && u > 0.58) {
          tmpColor.copy(COL.crimson);
        } else if (curSteerAlpha > 0.1 && u > state.sandboxLayer / (NUM_LAYERS - 1) - 0.04) {
          tmpColor.copy(state.sandboxPref === "structured" ? COL.emerald : COL.copper);
        } else {
          tmpColor.copy(COL.ink);
        }
        beadMesh.setColorAt(i, tmpColor);
      }
      beadMesh.instanceMatrix.needsUpdate = true;
      if (beadMesh.instanceColor) beadMesh.instanceColor.needsUpdate = true;

      // Primary Copper Vector Beam positioned at active intervention layer
      const layerX = ((activeLayer >= 0 ? activeLayer : 22) / (NUM_LAYERS - 1) - 0.5) * SPAN;
      diffVectorGroup.position.x = lerp(diffVectorGroup.position.x, layerX, smooth);
      vecShaftMat.opacity = curDiffVecAlpha * curTransformerOpacity;
      diffVectorGroup.visible = vecShaftMat.opacity > 0.02;
      const vecScale = ch === 5 ? Math.max(0.2, state.sandboxAlpha * 0.78) : 1.0;
      diffVectorGroup.scale.setScalar(lerp(diffVectorGroup.scale.x, vecScale, smooth));

      // Secondary Crimson Vector Beam at Layer 24 (Combine / Interference mode)
      const l24X = (24 / (NUM_LAYERS - 1) - 0.5) * SPAN;
      secondVectorGroup.position.x = l24X;
      vec2Mat.opacity = curInterference * curTransformerOpacity * 0.92;
      secondVectorGroup.visible = vec2Mat.opacity > 0.02;

      // ---- Subsystem C: 100-Arrow 3D Vector Force Field Lattice (Chapter 5) ----
      fieldMat.opacity = curFieldAlpha * curTransformerOpacity * (state.sandboxAlpha > 0.01 ? 0.75 : 0.14);
      fieldGroup.visible = fieldMat.opacity > 0.02;
      fieldGroup.position.x = lerp(fieldGroup.position.x, layerX, smooth);
      if (fieldGroup.visible) {
        const fCol =
          curInterference > 0.3
            ? COL.crimson
            : state.sandboxPref === "structured"
            ? COL.emerald
            : COL.copper;
        fieldMat.color.lerp(fCol, smooth);

        for (let i = 0; i < FIELD_COUNT; i++) {
          const c = fieldCoords[i];
          dummy.position.copy(c);

          // Compute local force vector direction depending on active preference
          if (curInterference > 0.3) {
            tmpVec.set(
              Math.sin(c.y * 1.4 + time * 2.2),
              Math.cos(c.z * 1.5 - time * 2.0),
              Math.sin(c.x * 1.4 + time * 1.8)
            );
          } else if (state.sandboxPref === "structured") {
            tmpVec.set(0.5, -Math.sin(c.y * 1.8) * 0.7, 0.15);
          } else if (state.sandboxPref === "expand_acronyms") {
            tmpVec.set(
              0.4 + Math.sin(i * 1.9 + time) * 0.6,
              0.3 + Math.cos(i * 2.3) * 0.7,
              Math.sin(i * 0.7) * 0.6
            );
          } else {
            tmpVec.set(0.35, 1.0, 0.25);
          }
          tmpVec.normalize();
          dummy.quaternion.setFromUnitVectors(upAxis, tmpVec);
          const arrowScale = 0.35 + state.sandboxAlpha * 0.45;
          dummy.scale.set(arrowScale, arrowScale * 1.15, arrowScale);
          dummy.updateMatrix();
          fieldMesh.setMatrixAt(i, dummy.matrix);
        }
        fieldMesh.instanceMatrix.needsUpdate = true;
      }
    }

    // ---- Smooth Cinematic Camera Choreography ----
    world.position.x = lerp(world.position.x, preset.shiftX, smooth);
    world.position.y = lerp(world.position.y, preset.shiftY || 0, smooth);
    world.rotation.y = lerp(world.rotation.y, dragOrbitY + mouseX * 0.14, smooth);
    world.rotation.x = lerp(world.rotation.x, dragOrbitX - mouseY * 0.08, smooth);

    targetCam.set(preset.pos[0], preset.pos[1], preset.pos[2]);
    targetLook.set(preset.look[0], preset.look[1], preset.look[2]);
    camera.position.lerp(targetCam, smooth * 0.85);
    curLook.lerp(targetLook, smooth * 0.85);
    camera.lookAt(curLook);

    renderer.render(scene, camera);
  }

  animate();

  return {
    setChapter(ch) {
      state.chapter = ch;
    },
    setSandbox({ pref, layer, alpha }) {
      if (pref !== undefined) state.sandboxPref = pref;
      if (layer !== undefined) state.sandboxLayer = layer;
      if (alpha !== undefined) state.sandboxAlpha = alpha;
    },
    setExtracted(flag) {
      state.extractSubtracted = Boolean(flag);
    },
  };
}

function createNoopController() {
  return {
    setChapter: () => {},
    setSandbox: () => {},
    setExtracted: () => {},
  };
}
