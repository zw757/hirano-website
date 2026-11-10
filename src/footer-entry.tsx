import React from "react";
import { createRoot } from "react-dom/client";
import { HeatMap } from "./components/ui/HeatMap";
document.querySelectorAll("[data-footer-heat]").forEach(element => createRoot(element).render(<HeatMap />));
