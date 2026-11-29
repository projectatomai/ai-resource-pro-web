export function installOutro(THREE, tl, DURATION) {
const canvas = document.getElementById("logo3d");
const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(window.devicePixelRatio || 1);
renderer.setSize(1920, 1080, false);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(30, 1920 / 1080, 1, 3000);
camera.position.z = 324;
scene.add(new THREE.AmbientLight(0xffffff, 0.9));
const key = new THREE.DirectionalLight(0xffffff, 2.4);
key.position.set(-80, 90, 240);
scene.add(key);
const rim = new THREE.DirectionalLight(0x7cc4f2, 2.2);
rim.position.set(160, -40, 90);
scene.add(rim);
const logo = new THREE.Group();
[["3 49.94 7.14 57.11 56.86 57.11 36.14 21.24 32 28.41 44.43 49.94", 0x46aae9],
 ["56.86 57.11 61 49.94 36.14 6.89 15.43 42.76 23.71 42.76 36.14 21.24", 0x2a7fb8],
 ["36.14 6.89 27.86 6.89 3 49.94 44.43 49.94 40.29 42.76 15.43 42.76", 0xffffff]].forEach(([points, color]) => {
  const v = points.split(" ").map(Number), shape = new THREE.Shape();
  for (let i = 0; i < v.length; i += 2) {
    const x = v[i] - 32, y = 32 - v[i + 1];
    i ? shape.lineTo(x, y) : shape.moveTo(x, y);
  }
  shape.closePath();
  const geometry = new THREE.ExtrudeGeometry(shape, { depth: 9, bevelEnabled: true, bevelSize: 0.5, bevelThickness: 0.7, bevelSegments: 3 });
  geometry.translate(0, 0, -4.5);
  logo.add(new THREE.Mesh(geometry, new THREE.MeshStandardMaterial({ color, metalness: 0.2, roughness: 0.32 })));
});
logo.position.y = 26;
scene.add(logo);
const state = { spin: 0, idle: 0 };
function draw() {
  const left = 1 - state.spin;
  logo.rotation.y = -Math.PI * 11.8 * Math.pow(left, 2.5) + (0.24 * Math.sin(state.idle * 2.4) + 0.1) * state.spin;
  logo.rotation.x = -0.1 * state.spin;
  logo.position.z = 243 * left;
  logo.position.y = 26 * state.spin * state.spin;
  key.position.x = -140 + 150 * state.idle;
  renderer.render(scene, camera);
}
tl.fromTo("#logo3d", { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "none" }, 4.75);
tl.to(state, { spin: 1, duration: 3.2, ease: "power1.out" }, 4.31);
tl.to(state, { idle: 1, duration: DURATION, ease: "none" }, 0);
tl.eventCallback("onUpdate", draw);
draw();

}
