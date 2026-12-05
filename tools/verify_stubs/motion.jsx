import React from "react";
const strip = ({initial,animate,exit,whileInView,whileHover,viewport,variants,transition,layout,style,...r}) => {
  const s = {...(style||{})}; for (const k of Object.keys(s)) if (s[k] && typeof s[k]==='object' && 'get' in s[k]) delete s[k];
  return {...r, style:s};
};
const cache = {};
export const motion = new Proxy({}, { get: (_, tag) => cache[tag] ||= React.forwardRef((p, ref) => React.createElement(tag, {...strip(p), ref})) });
const mv = (v=0) => ({ get:()=>v, getPrevious:()=>v, set(){}, on(){return()=>{}} });
export const useScroll = () => ({ scrollY: mv(), scrollYProgress: mv() });
export const useTransform = () => mv();
export const useMotionValueEvent = () => {};
export const useInView = () => false;
export const useReducedMotion = () => true;
export const AnimatePresence = ({children}) => children;
export const LayoutGroup = ({children}) => children;
export const MotionConfig = ({children}) => children;
export const animate = () => ({ stop(){} });
