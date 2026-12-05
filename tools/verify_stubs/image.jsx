import React from "react";
export default function Image({fill, sizes, src, alt, className, ...r}) { return <img src={src} alt={alt} className={className} style={fill?{position:'absolute',inset:0,width:'100%',height:'100%'}:undefined} {...r}/>; }
