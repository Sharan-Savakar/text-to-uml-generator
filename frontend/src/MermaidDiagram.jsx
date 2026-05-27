import { useEffect, useRef } from "react";
import mermaid from "mermaid";

mermaid.initialize({
  startOnLoad: true,
});

export default function MermaidDiagram({ chart }) {
  const elementRef = useRef(null);

  useEffect(() => {
    if (!chart) return;

    const renderDiagram = async () => {
      const { svg } = await mermaid.render(
        "diagram-" + Date.now(),
        chart
      );

      elementRef.current.innerHTML = svg;
    };

    renderDiagram();
  }, [chart]);

  return <div ref={elementRef}></div>;
}