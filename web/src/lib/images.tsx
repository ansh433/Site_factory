"use client";
import { createContext, useContext } from "react";

const Ctx = createContext<Record<string, string>>({});
export const ImagesProvider = Ctx.Provider;
export const useImages = () => useContext(Ctx);
