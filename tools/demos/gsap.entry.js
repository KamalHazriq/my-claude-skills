import gsap from 'gsap';import {ScrollTrigger} from 'gsap/ScrollTrigger';import {SplitText} from 'gsap/SplitText';import {DrawSVGPlugin} from 'gsap/DrawSVGPlugin';import {MorphSVGPlugin} from 'gsap/MorphSVGPlugin';import {Flip} from 'gsap/Flip';import {MotionPathPlugin} from 'gsap/MotionPathPlugin';
gsap.registerPlugin(ScrollTrigger,SplitText,DrawSVGPlugin,MorphSVGPlugin,Flip,MotionPathPlugin);
// loop(): one endless timeline, or one still picture for people who asked their device for less motion
const still=matchMedia('(prefers-reduced-motion:reduce)').matches,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const loop=(f,at=.72)=>{const t=gsap.timeline({repeat:-1,repeatDelay:.5,defaults:{ease:'power3.out',duration:.6}});f(t);if(still)t.pause().time(t.duration()*at);return t};
Object.assign(window,{gsap,ScrollTrigger,SplitText,Flip,MotionPathPlugin,still,$,$$,loop});
