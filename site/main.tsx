import { createElement, Component, type ReactNode } from "react";
import { createRoot } from "react-dom/client";
import App from "../full/map/v14/page_v11.canvas.tsx";

type BoundaryState = { error: Error | null };

class Boundary extends Component<{ children: ReactNode }, BoundaryState> {
  state: BoundaryState = { error: null };
  static getDerivedStateFromError(error: Error): BoundaryState {
    return { error };
  }
  render() {
    if (this.state.error) {
      return createElement("pre", { className: "boot-error" }, this.state.error.stack || this.state.error.message);
    }
    return this.props.children;
  }
}

const root = document.getElementById("root");
if (root) {
  root.replaceChildren();
  createRoot(root).render(createElement(Boundary, null, createElement(App)));
}
