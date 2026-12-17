/* Restrained Luxury Three.js + Custom GLSL WebGL Engine (Obsidian, Platinum Silver, Warm Champagne) */

export function initWebGLScenes(THREE) {
  const backdrop = createTransformerBrainScene(THREE);
  const compass = createLatentCompassScene(THREE);
  return { backdrop, compass };
}

/**
 * Scene 1: Full-Viewport 36-Layer Qwen3-8B Frosted Crystal Transformer
 */
function createTransformerBrainScene(THREE) {
  const container = document.getElementById("webgl-backdrop");
  if (!container) return { setMode: () => {} };

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({
      antialias: true,
      alpha: true,
      powerPreference: "high-performance",
    });
  } catch (err) {
    console.warn("WebGL unavailable:", err);
    return { setMode: () => {} };
  }

  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.08;
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x050609, 0.025);

  const camera = new THREE.PerspectiveCamera(
    42,
    window.innerWidth / window.innerHeight,
    0.1,
    120
  );
  camera.position.set(10.8, 3.6, 17.8);

  const root = new THREE.Group();
  root.position.set(3.2, 0.15, 0);
  scene.add(root);

  // 36 Frosted Crystal Glass Transformer Layers
  const NUM_LAYERS = 36;
  const LAYER_SPAN = 18.5;
  const layerRings = [];

  const glassVertexShader = `
    varying vec3 vNormal;
    varying vec3 vViewPos;
    void main() {
      vec4 mvPosition = modelViewMatrix * vec4(position, 1.0);
      vNormal = normalize(normalMatrix * normal);
      vViewPos = -mvPosition.xyz;
      gl_Position = projectionMatrix * mvPosition;
    }
  `;

  const glassFragmentShader = `
    uniform vec3 uColor;
    uniform float uHighlight;
    uniform float uTime;
    varying vec3 vNormal;
    varying vec3 vViewPos;
    void main() {
      vec3 N = normalize(vNormal);
      vec3 V = normalize(vViewPos);
      float fresnel = pow(1.0 - abs(dot(N, V)), 2.2);
      float breathe = 0.88 + 0.12 * sin(uTime * 2.2);
      float alpha = mix(0.08, 0.44, fresnel) + uHighlight * 0.52 * breathe;
      vec3 col = mix(uColor, vec3(0.98, 0.96, 0.93), uHighlight * 0.4 + fresnel * 0.35);
      gl_FragColor = vec4(col, clamp(alpha, 0.0, 0.92));
    }
  `;

  const ringGeo = new THREE.TorusGeometry(2.35, 0.036, 18, 84);
  for (let i = 0; i < NUM_LAYERS; i++) {
    const t = i / (NUM_LAYERS - 1);
    const x = (t - 0.5) * LAYER_SPAN;
    const mat = new THREE.ShaderMaterial({
      vertexShader: glassVertexShader,
      fragmentShader: glassFragmentShader,
      uniforms: {
        uColor: { value: new THREE.Color(0x8a95a8) },
        uHighlight: { value: 0.0 },
        uTime: { value: 0.0 },
      },
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
      side: THREE.DoubleSide,
    });
    const mesh = new THREE.Mesh(ringGeo, mat);
    mesh.position.set(x, 0, 0);
    mesh.rotation.y = Math.PI / 2;
    const scale = 0.86 + 0.22 * Math.sin(t * Math.PI);
    mesh.scale.setScalar(scale);
    root.add(mesh);
    layerRings.push({ mesh, mat, index: i, baseScale: scale });
  }

  // Frosted Platinum Prompt Token Prisms (visible in Prompt Memory mode before Layer 0)
  const promptGroup = new THREE.Group();
  root.add(promptGroup);
  const prismGeo = new THREE.BoxGeometry(0.36, 0.36, 0.36);
  const promptCubes = [];
  for (let i = 0; i < 9; i++) {
    const mat = new THREE.MeshBasicMaterial({
      color: 0xe4e8f0,
      transparent: true,
      opacity: 0.0,
      blending: THREE.AdditiveBlending,
    });
    const cube = new THREE.Mesh(prismGeo, mat);
    const col = i % 3;
    const row = Math.floor(i / 3) - 1;
    cube.position.set(-LAYER_SPAN / 2 - 1.35 - col * 0.68, row * 0.68, (col - 1) * 0.32);
    const edges = new THREE.LineSegments(
      new THREE.EdgesGeometry(prismGeo),
      new THREE.LineBasicMaterial({ color: 0xf8fafc, transparent: true, opacity: 0.0 })
    );
    cube.add(edges);
    promptGroup.add(cube);
    promptCubes.push({ cube, mat, edgeMat: edges.material, idx: i });
  }

  // Minimal Champagne Steering Vector Beams at Layer 22 & Layer 24
  function createVectorBeam(layerIdx, colorHex, dirVec) {
    const x = (layerIdx / (NUM_LAYERS - 1) - 0.5) * LAYER_SPAN;
    const grp = new THREE.Group();
    grp.position.set(x, 0, 0);

    const shaftGeo = new THREE.CylinderGeometry(0.036, 0.036, 3.3, 16);
    const coneGeo = new THREE.ConeGeometry(0.16, 0.5, 20);
    const mat = new THREE.MeshBasicMaterial({
      color: colorHex,
      transparent: true,
      opacity: 0.0,
      blending: THREE.AdditiveBlending,
    });
    const shaft = new THREE.Mesh(shaftGeo, mat);
    shaft.position.y = 1.65;
    const cone = new THREE.Mesh(coneGeo, mat);
    cone.position.y = 3.45;
    grp.add(shaft, cone);

    grp.quaternion.setFromUnitVectors(
      new THREE.Vector3(0, 1, 0),
      dirVec.clone().normalize()
    );
    root.add(grp);
    return { grp, mat };
  }

  const beamL22 = createVectorBeam(22, 0xe0b887, new THREE.Vector3(0.08, 1.0, 0.3));
  const beamL24 = createVectorBeam(24, 0xd4868f, new THREE.Vector3(-0.08, -0.78, 0.88));

  // 2,000 Fine Silk-Light Residual Stream Particles (Platinum -> Champagne)
  const PARTICLE_COUNT = 2000;
  const pPositions = new Float32Array(PARTICLE_COUNT * 3);
  const pSeeds = new Float32Array(PARTICLE_COUNT * 3);
  for (let i = 0; i < PARTICLE_COUNT; i++) {
    pSeeds[i * 3] = Math.random();
    pSeeds[i * 3 + 1] = 0.22 + Math.pow(Math.random(), 0.78) * 1.55;
    pSeeds[i * 3 + 2] = Math.random() * Math.PI * 2;
  }

  const particleGeo = new THREE.BufferGeometry();
  particleGeo.setAttribute("position", new THREE.BufferAttribute(pPositions, 3));
  particleGeo.setAttribute("aSeed", new THREE.BufferAttribute(pSeeds, 3));

  const particleUniforms = {
    uTime: { value: 0.0 },
    uSpan: { value: LAYER_SPAN },
    uSteerStrength: { value: 0.0 },
    uInterference: { value: 0.0 },
    uColorStart: { value: new THREE.Color(0xcbd5e1) },
    uColorEnd: { value: new THREE.Color(0xe0b887) },
    uPixelRatio: { value: Math.min(window.devicePixelRatio || 1, 2) },
  };

  const particleMat = new THREE.ShaderMaterial({
    uniforms: particleUniforms,
    vertexShader: `
      attribute vec3 aSeed;
      uniform float uTime;
      uniform float uSpan;
      uniform float uSteerStrength;
      uniform float uInterference;
      uniform float uPixelRatio;
      varying float vProgress;
      varying float vDeflect;
      void main() {
        float progress = fract(aSeed.x + uTime * (0.068 + 0.032 * fract(aSeed.z)));
        vProgress = progress;
        float x = (progress - 0.5) * uSpan;
        float angle = aSeed.z + progress * 3.6 + uTime * 0.32;
        float rad = aSeed.y * (0.85 + 0.22 * sin(progress * 3.14159));

        float bend = smoothstep(0.56, 0.73, progress);
        vDeflect = bend * max(uSteerStrength, uInterference);

        float y = sin(angle) * rad + bend * uSteerStrength * 2.1;
        float z = cos(angle) * rad + bend * uSteerStrength * 0.75;

        float turb = smoothstep(0.58, 0.79, progress) * uInterference;
        y += sin(progress * 26.0 + aSeed.z * 7.0 + uTime * 2.6) * turb * 1.35;
        z += cos(progress * 22.0 + aSeed.x * 13.0 - uTime * 2.3) * turb * 1.5;

        vec4 mvPosition = modelViewMatrix * vec4(x, y, z, 1.0);
        gl_Position = projectionMatrix * mvPosition;
        gl_PointSize = (28.0 / max(1.5, -mvPosition.z)) * uPixelRatio * (0.85 + 0.55 * vDeflect);
      }
    `,
    fragmentShader: `
      uniform vec3 uColorStart;
      uniform vec3 uColorEnd;
      varying float vProgress;
      varying float vDeflect;
      void main() {
        float d = length(gl_PointCoord - vec2(0.5));
        if (d > 0.5) discard;
        float glow = pow(1.0 - d * 2.0, 1.8);
        vec3 col = mix(uColorStart, uColorEnd, smoothstep(0.4, 0.76, vProgress));
        col = mix(col, vec3(1.0, 0.97, 0.92), vDeflect * 0.35);
        float edgeFade = smoothstep(0.0, 0.06, vProgress) * (1.0 - smoothstep(0.94, 1.0, vProgress));
        gl_FragColor = vec4(col, glow * 0.95 * edgeFade);
      }
    `,
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
  });

  root.add(new THREE.Points(particleGeo, particleMat));

  const MODES = {
    prompt: {
      steer: 0.0,
      interference: 0.0,
      promptAlpha: 0.82,
      beam22: 0.0,
      beam24: 0.0,
      colStart: new THREE.Color(0xe4e8f0),
      colEnd: new THREE.Color(0xcfd7e6),
      activeLayers: [0, 1],
    },
    steering: {
      steer: 1.0,
      interference: 0.0,
      promptAlpha: 0.0,
      beam22: 0.92,
      beam24: 0.0,
      colStart: new THREE.Color(0xaab4c4),
      colEnd: new THREE.Color(0xe0b887),
      activeLayers: [22],
    },
    interference: {
      steer: 0.35,
      interference: 1.0,
      promptAlpha: 0.0,
      beam22: 0.85,
      beam24: 0.85,
      colStart: new THREE.Color(0xe0b887),
      colEnd: new THREE.Color(0xd4868f),
      activeLayers: [22, 24],
    },
  };

  let currentMode = "steering";
  let target = MODES[currentMode];

  // Smooth drag orbit & subtle parallax
  let isDragging = false;
  let prevX = 0;
  let prevY = 0;
  let userRotY = -0.26;
  let userRotX = 0.13;
  let mouseX = 0;
  let mouseY = 0;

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
      userRotY += (e.clientX - prevX) * 0.0045;
      userRotX = Math.max(-0.5, Math.min(0.6, userRotX + (e.clientY - prevY) * 0.0035));
      prevX = e.clientX;
      prevY = e.clientY;
    }
  });

  window.addEventListener("resize", () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
  });

  const clock = new THREE.Clock();
  const lerp = (a, b, t) => a + (b - a) * t;
  const baseRingCol = new THREE.Color(0x647082);
  const champagneCol = new THREE.Color(0xe0b887);
  const platinumCol = new THREE.Color(0xe4e8f0);
  const roseCol = new THREE.Color(0xd4868f);

  function animate() {
    requestAnimationFrame(animate);
    const dt = Math.min(clock.getDelta(), 0.05);
    const elapsed = clock.elapsedTime;
    const smooth = 1.0 - Math.exp(-dt * 4.0);

    particleUniforms.uTime.value = elapsed;
    particleUniforms.uSteerStrength.value = lerp(particleUniforms.uSteerStrength.value, target.steer, smooth);
    particleUniforms.uInterference.value = lerp(particleUniforms.uInterference.value, target.interference, smooth);
    particleUniforms.uColorStart.value.lerp(target.colStart, smooth);
    particleUniforms.uColorEnd.value.lerp(target.colEnd, smooth);

    beamL22.mat.opacity = lerp(beamL22.mat.opacity, target.beam22, smooth);
    beamL24.mat.opacity = lerp(beamL24.mat.opacity, target.beam24, smooth);

    for (const p of promptCubes) {
      p.mat.opacity = lerp(p.mat.opacity, target.promptAlpha * 0.24, smooth);
      p.edgeMat.opacity = lerp(p.edgeMat.opacity, target.promptAlpha * 0.72, smooth);
      p.cube.rotation.x = elapsed * 0.25 + p.idx * 0.2;
      p.cube.rotation.y = elapsed * 0.32 + p.idx * 0.15;
    }

    for (const r of layerRings) {
      r.mat.uniforms.uTime.value = elapsed;
      const isHot = target.activeLayers.includes(r.index);
      const hotCol =
        r.index === 24 && currentMode === "interference"
          ? roseCol
          : r.index === 22
          ? champagneCol
          : platinumCol;
      r.mat.uniforms.uColor.value.lerp(isHot ? hotCol : baseRingCol, smooth);
      r.mat.uniforms.uHighlight.value = lerp(r.mat.uniforms.uHighlight.value, isHot ? 1.0 : 0.0, smooth);
      const s = lerp(r.mesh.scale.x, r.baseScale * (isHot ? 1.12 : 1.0), smooth);
      r.mesh.scale.setScalar(s);
    }

    const scrollFrac = Math.min(
      1,
      window.scrollY / Math.max(1, document.body.scrollHeight - window.innerHeight)
    );
    root.rotation.y = lerp(root.rotation.y, userRotY + scrollFrac * 0.75 + mouseX * 0.1, smooth);
    root.rotation.x = lerp(root.rotation.x, userRotX - mouseY * 0.06 + scrollFrac * 0.14, smooth);
    root.position.x = lerp(root.position.x, 3.2 - scrollFrac * 3.0, smooth);

    camera.lookAt(0.8, 0, 0);
    renderer.render(scene, camera);
  }
  animate();

  return {
    setMode(mode) {
      if (MODES[mode]) {
        currentMode = mode;
        target = MODES[mode];
      }
    },
  };
}

/**
 * Scene 2: Minimalist 3D Residual-Space Compass (Platinum h + Champagne alpha*v -> Steered h')
 */
function createLatentCompassScene(THREE) {
  const canvas = document.getElementById("latent-compass-canvas");
  if (!canvas) return { updateState: () => {} };

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  } catch (err) {
    return { updateState: () => {} };
  }

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(40, 1.4, 0.1, 60);
  camera.position.set(4.2, 2.5, 5.5);
  camera.lookAt(0, 0.35, 0);

  const stage = new THREE.Group();
  scene.add(stage);

  // Delicate platinum geodesic sphere
  const sphereWire = new THREE.LineSegments(
    new THREE.EdgesGeometry(new THREE.IcosahedronGeometry(2.35, 1)),
    new THREE.LineBasicMaterial({ color: 0x3f4756, transparent: true, opacity: 0.38 })
  );
  stage.add(sphereWire);

  // Subtle champagne target zone cone
  const coneMat = new THREE.MeshBasicMaterial({
    color: 0xe0b887,
    transparent: true,
    opacity: 0.1,
    side: THREE.DoubleSide,
    blending: THREE.AdditiveBlending,
    depthWrite: false,
  });
  const targetCone = new THREE.Mesh(new THREE.ConeGeometry(0.9, 2.25, 32, 1, true), coneMat);
  targetCone.position.set(1.1, 1.0, 0.18);
  targetCone.rotation.z = -Math.PI * 0.27;
  stage.add(targetCone);

  // Subtle rose drift halo if task accuracy dips
  const driftMat = new THREE.MeshBasicMaterial({
    color: 0xd4868f,
    transparent: true,
    opacity: 0.05,
    side: THREE.DoubleSide,
    blending: THREE.AdditiveBlending,
  });
  const driftRing = new THREE.Mesh(new THREE.RingGeometry(2.4, 2.58, 48), driftMat);
  driftRing.rotation.x = Math.PI / 2;
  stage.add(driftRing);

  function makeVector(colorHex) {
    const geom = new THREE.BufferGeometry().setFromPoints([
      new THREE.Vector3(0, 0, 0),
      new THREE.Vector3(0, 1, 0),
    ]);
    const mat = new THREE.LineBasicMaterial({ color: colorHex });
    const line = new THREE.Line(geom, mat);
    const tip = new THREE.Mesh(
      new THREE.SphereGeometry(0.095, 18, 18),
      new THREE.MeshBasicMaterial({ color: colorHex })
    );
    stage.add(line, tip);
    return { geom, tip, mat };
  }

  const vecH = makeVector(0x94a3b8); // Base h (silver)
  const vecDelta = makeVector(0xe0b887); // Steering shift alpha * v (champagne)
  const vecResult = makeVector(0xf5f6f8); // Resulting h' (bright platinum)

  const baseH = new THREE.Vector3(-0.35, 1.5, 0.22);
  let targetAlpha = 1.5;
  let targetNormScale = 1.0;
  let targetTaskScore = 1.0;
  let curAlpha = 1.5;
  let curNormScale = 1.0;

  function setLine(obj, a, b) {
    const pos = obj.geom.attributes.position;
    pos.setXYZ(0, a.x, a.y, a.z);
    pos.setXYZ(1, b.x, b.y, b.z);
    pos.needsUpdate = true;
    obj.tip.position.copy(b);
  }

  function resize() {
    const rect = canvas.parentElement.getBoundingClientRect();
    if (rect.width < 10 || rect.height < 10) return;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(rect.width, rect.height, false);
    camera.aspect = rect.width / rect.height;
    camera.updateProjectionMatrix();
  }
  resize();
  window.addEventListener("resize", resize);

  const clock = new THREE.Clock();
  const colOk = new THREE.Color(0xf5f6f8);
  const colDrift = new THREE.Color(0xd4868f);

  function animate() {
    requestAnimationFrame(animate);
    const dt = Math.min(clock.getDelta(), 0.05);
    const smooth = 1.0 - Math.exp(-dt * 6.0);

    curAlpha += (targetAlpha - curAlpha) * smooth;
    curNormScale += (targetNormScale - curNormScale) * smooth;

    const shift = new THREE.Vector3(1.12, -0.18, 0.12)
      .normalize()
      .multiplyScalar(curAlpha * (0.52 + curNormScale * 0.42));
    const res = baseH.clone().add(shift);

    setLine(vecH, new THREE.Vector3(0, 0, 0), baseH);
    setLine(vecDelta, baseH, res);
    setLine(vecResult, new THREE.Vector3(0, 0, 0), res);
    vecDelta.tip.visible = curAlpha > 0.02;

    vecResult.mat.color.lerp(targetTaskScore < 0.8 ? colDrift : colOk, smooth);
    vecResult.tip.material.color.lerp(targetTaskScore < 0.8 ? colDrift : colOk, smooth);
    driftMat.opacity += ((targetTaskScore < 0.85 ? 0.45 : 0.05) - driftMat.opacity) * smooth;

    stage.rotation.y = Math.sin(clock.elapsedTime * 0.28) * 0.32 - 0.15;
    renderer.render(scene, camera);
  }
  animate();

  return {
    updateState({ alpha, normScale, taskScore }) {
      targetAlpha = alpha;
      targetNormScale = normScale;
      targetTaskScore = taskScore;
    },
  };
}
