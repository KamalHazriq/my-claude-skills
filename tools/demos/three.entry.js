import {Scene,Color,PerspectiveCamera,WebGLRenderer,HemisphereLight,DirectionalLight,PointLight,Mesh,MeshStandardMaterial,MeshPhysicalMaterial,MeshBasicMaterial,SphereGeometry,ConeGeometry,CylinderGeometry,CapsuleGeometry,TorusGeometry,TorusKnotGeometry,IcosahedronGeometry,LatheGeometry,TubeGeometry,ExtrudeGeometry,PlaneGeometry,CatmullRomCurve3,Shape,Vector2,Vector3,Group,CanvasTexture,SRGBColorSpace,RepeatWrapping,PMREMGenerator,AnimationMixer,AnimationClip,NumberKeyframeTrack,ShaderMaterial,InstancedMesh,Object3D,Raycaster,StereoCamera,ACESFilmicToneMapping} from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
const T={Scene,Color,PointLight,Mesh,MeshStandardMaterial,MeshPhysicalMaterial,MeshBasicMaterial,ConeGeometry,CylinderGeometry,CapsuleGeometry,TorusGeometry,TorusKnotGeometry,IcosahedronGeometry,LatheGeometry,TubeGeometry,ExtrudeGeometry,PlaneGeometry,CatmullRomCurve3,Shape,Vector2,Vector3,Group,CanvasTexture,SRGBColorSpace,RepeatWrapping,AnimationMixer,AnimationClip,NumberKeyframeTrack,ShaderMaterial,InstancedMesh,Object3D,Raycaster,StereoCamera,ACESFilmicToneMapping,EffectComposer,RenderPass,UnrealBloomPass,OutputPass};
// One small helper so every demo is only the part that matters: a scene, soft light, drag to turn, and a loop.
function stage(o={}){
  const r=new WebGLRenderer({antialias:true}),s=new Scene(),c=new PerspectiveCamera(o.fov||32,1,.1,200),at=new Vector3(...(o.at||[0,.6,0]));
  r.setPixelRatio(Math.min(devicePixelRatio||1,2));r.shadowMap.enabled=true;r.domElement.style.cssText='position:absolute;inset:0;touch-action:none';document.body.prepend(r.domElement);
  s.background=new Color(o.bg||'#eee');c.position.set(...(o.cam||[0,3,8]));
  const ctl=new OrbitControls(c,r.domElement);ctl.target.copy(at);ctl.enableZoom=ctl.enablePan=false;ctl.enableDamping=true;ctl.update();
  if(!o.dark){s.add(new HemisphereLight('#fff',o.bounce||o.bg||'#888',1.9));const d=new DirectionalLight('#fff',2.6);d.position.set(3.5,7,4.5);d.castShadow=true;d.shadow.mapSize.set(1024,1024);d.shadow.radius=6;Object.assign(d.shadow.camera,{left:-6,right:6,top:6,bottom:-6});d.shadow.bias=-.0005;d.shadow.normalBias=.03;s.add(d)}
  const mat=(m,x={})=>typeof m=='string'?new MeshStandardMaterial({color:m,roughness:.55,...x}):m;
  const mesh=(g,m,x=0,y=0,z=0,to=s)=>{const k=new Mesh(g,mat(m));k.position.set(x,y,z);k.castShadow=k.receiveShadow=true;to.add(k);return k};
  const floor=(m,size=60)=>{const f=mesh(new PlaneGeometry(size,size),mat(m,{roughness:1}));f.rotation.x=-Math.PI/2;f.castShadow=false;return f};
  const room=()=>{const p=new PMREMGenerator(r);s.environment=p.fromScene(new RoomEnvironment(),.04).texture};
  let draw=()=>r.render(s,c);const size=()=>{r.setSize(innerWidth,innerHeight);c.aspect=innerWidth/innerHeight;const F=o.fov||32;c.fov=c.aspect<1.4?2*Math.atan(Math.tan(F*Math.PI/360)*1.4/c.aspect)*180/Math.PI:F;c.updateProjectionMatrix();o.resize&&o.resize()};addEventListener('resize',size);size();
  const still=matchMedia('(prefers-reduced-motion:reduce)').matches;let last=0;
  const loop=f=>{if(still){for(let t=0;t<2.9;t+=1/30)f(t,1/30);draw();ctl.addEventListener('change',draw);return}
    r.setAnimationLoop(ms=>{const t=ms/1000,d=Math.min(.05,t-last);last=t;f(t,d);ctl.update();draw()})};
  return{r,s,c,ctl,mat,mesh,floor,room,loop,still,set draw(f){draw=f}}}
const box=(x,y=x,z=x,q=.08)=>new RoundedBoxGeometry(x,y,z,4,Math.min(q,x/2,y/2,z/2)),ball=(q,n=48)=>new SphereGeometry(q,n,n>>1);
const back=x=>{x=Math.min(1,Math.max(0,x));return 1-Math.pow(1-x,4)},mix=(a,b,k)=>a+(b-a)*k;
Object.assign(window,{T,stage,box,ball,back,mix});
