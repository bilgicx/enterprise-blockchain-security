/**
 * Zero-Dependency Built-In Mermaid-to-SVG Renderer
 * Guarantees crisp institutional SVG diagrams for graph/flowchart, sequenceDiagram,
 * timeline, and gantt even in air-gapped environments or when external CDN is blocked.
 */
(function () {
  function esc(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function stripQuotes(s) {
    s = (s || "").trim();
    if ((s.startsWith('"') && s.endsWith('"')) || (s.startsWith("'") && s.endsWith("'"))) {
      return s.slice(1, -1);
    }
    return s;
  }

  function cleanLabel(s) {
    return stripQuotes(s).replace(/<br\s*\/?>/gi, " / ").replace(/\s+/g, " ").trim();
  }

  function wrapLines(text, maxChars) {
    const words = (text || "").split(/\s+/);
    const lines = [];
    let cur = "";
    for (const w of words) {
      if ((cur + " " + w).trim().length > maxChars && cur.length > 0) {
        lines.push(cur.trim());
        cur = w;
      } else {
        cur = (cur + " " + w).trim();
      }
    }
    if (cur) lines.push(cur.trim());
    return lines.length ? lines : [""];
  }

  function getPalette(isDark) {
    return isDark
      ? {
          bg: "#0b1220",
          subBg: "rgba(15, 23, 42, 0.85)",
          subBorder: "#0891b2",
          subText: "#22d3ee",
          nodeBg: "#111c33",
          nodeBorder: "#334155",
          nodeAccent: "#06b6d4",
          text: "#f1f5f9",
          muted: "#94a3b8",
          edge: "#64748b",
          edgeLabelBg: "#0f172a",
          actorBg: "#1e293b",
          noteBg: "rgba(245, 158, 11, 0.14)",
          noteBorder: "#f59e0b"
        }
      : {
          bg: "#f8fafc",
          subBg: "#f1f5f9",
          subBorder: "#0284c7",
          subText: "#0369a1",
          nodeBg: "#ffffff",
          nodeBorder: "#cbd5e1",
          nodeAccent: "#0284c7",
          text: "#0f172a",
          muted: "#475569",
          edge: "#64748b",
          edgeLabelBg: "#ffffff",
          actorBg: "#e2e8f0",
          noteBg: "#fef3c7",
          noteBorder: "#d97706"
        };
  }

  function parseNodeToken(tok, nodeMap, currentSubgraph) {
    tok = tok.trim();
    if (!tok) return null;
    // Match ID followed by optional shape brackets: A["Label"], A(Label), A{Label}, A[(Label)], A((Label)), A[[Label]]
    const m = tok.match(/^([A-Za-z0-9_.-]+)\s*(?:\[\[([\s\S]*?)\]\]|\[\(([\s\S]*?)\)\]|\(\(([\s\S]*?)\)\)|\[([\s\S]*?)\]|\(([\s\S]*?)\)|\{([\s\S]*?)\})?$/);
    if (!m) return null;
    const id = m[1];
    const rawLabel = m[2] || m[3] || m[4] || m[5] || m[6] || m[7];
    const shape = m[7] ? "diamond" : (m[4] ? "circle" : (m[3] ? "db" : "rect"));
    if (!nodeMap[id]) {
      nodeMap[id] = {
        id,
        label: rawLabel ? cleanLabel(rawLabel) : id,
        shape,
        subgraph: currentSubgraph || null
      };
    } else {
      if (rawLabel && nodeMap[id].label === id) {
        nodeMap[id].label = cleanLabel(rawLabel);
      }
      if (currentSubgraph && !nodeMap[id].subgraph) {
        nodeMap[id].subgraph = currentSubgraph;
      }
    }
    return id;
  }

  function renderFlowchart(code, isDark) {
    const pal = getPalette(isDark);
    const lines = code.split(/\r?\n/).map(l => l.trim()).filter(l => l && !l.startsWith("%%"));
    const header = lines[0] || "flowchart TD";
    const isHorizontal = /\b(LR|RL)\b/i.test(header);

    const subgraphs = []; // { id, title, nodes: [] }
    const sgStack = [];
    const nodeMap = {};
    const edges = [];

    for (let i = 1; i < lines.length; i++) {
      const line = lines[i];
      if (/^(direction|style|classDef|class|linkStyle|click)\b/i.test(line)) continue;

      const sgMatch = line.match(/^subgraph\s+([A-Za-z0-9_.-]+)?\s*(?:\[([^\]]+)\]|(.+))?$/i);
      if (sgMatch) {
        const sgId = sgMatch[1] || `sg_${subgraphs.length}`;
        const sgTitle = cleanLabel(sgMatch[2] || sgMatch[3] || sgId);
        const sg = { id: sgId, title: sgTitle, nodes: [] };
        subgraphs.push(sg);
        sgStack.push(sg);
        continue;
      }
      if (/^end$/i.test(line)) {
        sgStack.pop();
        continue;
      }

      const curSg = sgStack.length ? sgStack[sgStack.length - 1].id : null;

      // Split chained arrows: A --> B --> C or A -->|lbl| B
      const edgeRegex = /^(.+?)\s*(-->|==>|-\.->|---|-.-|==>\|([^|]+)\||-->\|([^|]+)\|)\s*(.+)$/;
      if (/(?:-->|==>|-\.->|---)/.test(line)) {
        // Handle multi-hop chain by splitting on arrow operators
        const parts = line.split(/\s*(==>(?:\|[^|]+\|)?|-->(?:\|[^|]+\|)?|-\.->(?:\|[^|]+\|)?|---(?:\|[^|]+\|)?)\s*/);
        for (let p = 0; p < parts.length - 2; p += 2) {
          const leftRaw = parts[p];
          const arrowRaw = parts[p + 1];
          const rightRaw = parts[p + 2];
          let lbl = "";
          const lblM = arrowRaw.match(/\|([^|]+)\|/);
          if (lblM) lbl = cleanLabel(lblM[1]);
          const dashed = arrowRaw.includes("-.");
          const thick = arrowRaw.includes("==");

          const leftIds = leftRaw.split(/\s*&\s*/).map(t => parseNodeToken(t, nodeMap, curSg)).filter(Boolean);
          const rightIds = rightRaw.split(/\s*&\s*/).map(t => parseNodeToken(t, nodeMap, curSg)).filter(Boolean);

          for (const u of leftIds) {
            for (const v of rightIds) {
              edges.push({ from: u, to: v, label: lbl, dashed, thick });
            }
          }
        }
      } else {
        const nid = parseNodeToken(line, nodeMap, curSg);
        if (nid && curSg) {
          const sgObj = subgraphs.find(s => s.id === curSg);
          if (sgObj && !sgObj.nodes.includes(nid)) sgObj.nodes.push(nid);
        }
      }
    }

    // Ensure subgraph node lists are populated
    Object.values(nodeMap).forEach(n => {
      if (n.subgraph) {
        const sgObj = subgraphs.find(s => s.id === n.subgraph);
        if (sgObj && !sgObj.nodes.includes(n.id)) sgObj.nodes.push(n.id);
      }
    });

    const nodes = Object.values(nodeMap);
    if (nodes.length === 0) return "";

    // Compute topological rank (layers)
    const rank = {};
    nodes.forEach(n => { rank[n.id] = 0; });
    for (let iter = 0; iter < nodes.length; iter++) {
      let changed = false;
      for (const e of edges) {
        if (e.from !== e.to && (rank[e.to] || 0) <= (rank[e.from] || 0)) {
          rank[e.to] = (rank[e.from] || 0) + 1;
          changed = true;
        }
      }
      if (!changed) break;
    }

    // Layout nodes
    const nodeW = 210;
    const nodeH = 56;
    const gapX = 54;
    const gapY = 44;
    const pad = 34;
    const pos = {};

    if (subgraphs.length > 0) {
      // Group by subgraph cleanly
      let cursorX = pad;
      let cursorY = pad;
      let maxW = 0;
      let maxH = 0;
      const sgBoxes = [];

      const ungrouped = nodes.filter(n => !n.subgraph);
      const groups = [...subgraphs.filter(s => s.nodes.length > 0)];
      if (ungrouped.length > 0) {
        groups.push({ id: "__ungrouped", title: "", nodes: ungrouped.map(n => n.id), hidden: true });
      }

      groups.forEach((sg, gIdx) => {
        const cols = isHorizontal ? 1 : Math.min(3, Math.max(1, sg.nodes.length));
        const rows = Math.ceil(sg.nodes.length / cols);
        const sgPad = 20;
        const headerH = sg.hidden ? 0 : 28;
        const boxW = cols * nodeW + (cols - 1) * 18 + sgPad * 2;
        const boxH = rows * nodeH + (rows - 1) * 18 + sgPad * 2 + headerH;

        const bx = isHorizontal ? cursorX : pad;
        const by = isHorizontal ? pad : cursorY;

        sg.nodes.forEach((nid, nIdx) => {
          const r = Math.floor(nIdx / cols);
          const c = nIdx % cols;
          pos[nid] = {
            x: bx + sgPad + c * (nodeW + 18),
            y: by + sgPad + headerH + r * (nodeH + 18),
            w: nodeW,
            h: nodeH
          };
        });

        if (!sg.hidden) {
          sgBoxes.push({ title: sg.title, x: bx, y: by, w: boxW, h: boxH });
        }

        if (isHorizontal) {
          cursorX += boxW + gapX;
          maxW = Math.max(maxW, cursorX);
          maxH = Math.max(maxH, by + boxH + pad);
        } else {
          cursorY += boxH + gapY;
          maxW = Math.max(maxW, bx + boxW + pad);
          maxH = Math.max(maxH, cursorY);
        }
      });

      const svgW = Math.max(640, maxW);
      const svgH = Math.max(240, maxH);
      return buildFlowSvg(svgW, svgH, nodes, edges, pos, sgBoxes, pal);
    } else {
      // Rank-based layout
      const layers = {};
      nodes.forEach(n => {
        const r = rank[n.id] || 0;
        if (!layers[r]) layers[r] = [];
        layers[r].push(n);
      });
      const layerKeys = Object.keys(layers).map(Number).sort((a, b) => a - b);
      let maxCross = 1;
      layerKeys.forEach(k => { maxCross = Math.max(maxCross, layers[k].length); });

      let svgW = 0;
      let svgH = 0;
      if (isHorizontal) {
        svgW = pad * 2 + layerKeys.length * nodeW + Math.max(0, layerKeys.length - 1) * gapX;
        svgH = pad * 2 + maxCross * nodeH + Math.max(0, maxCross - 1) * gapY;
        layerKeys.forEach((lk, li) => {
          const arr = layers[lk];
          const totalH = arr.length * nodeH + (arr.length - 1) * gapY;
          const startY = (svgH - totalH) / 2;
          arr.forEach((n, ni) => {
            pos[n.id] = { x: pad + li * (nodeW + gapX), y: startY + ni * (nodeH + gapY), w: nodeW, h: nodeH };
          });
        });
      } else {
        svgW = pad * 2 + maxCross * nodeW + Math.max(0, maxCross - 1) * gapX;
        svgH = pad * 2 + layerKeys.length * nodeH + Math.max(0, layerKeys.length - 1) * gapY;
        layerKeys.forEach((lk, li) => {
          const arr = layers[lk];
          const totalW = arr.length * nodeW + (arr.length - 1) * gapX;
          const startX = (svgW - totalW) / 2;
          arr.forEach((n, ni) => {
            pos[n.id] = { x: startX + ni * (nodeW + gapX), y: pad + li * (nodeH + gapY), w: nodeW, h: nodeH };
          });
        });
      }
      return buildFlowSvg(Math.max(520, svgW), Math.max(200, svgH), nodes, edges, pos, [], pal);
    }
  }

  function buildFlowSvg(svgW, svgH, nodes, edges, pos, sgBoxes, pal) {
    let out = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${svgW} ${svgH}" width="${svgW}" height="${svgH}" style="background:${pal.bg}; border-radius:10px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">`;
    out += `<defs><marker id="mmd-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="${pal.nodeAccent}"/></marker></defs>`;

    // Subgraphs
    for (const sg of sgBoxes) {
      out += `<rect x="${sg.x}" y="${sg.y}" width="${sg.w}" height="${sg.h}" rx="10" fill="${pal.subBg}" stroke="${pal.subBorder}" stroke-width="1.5" stroke-dasharray="5,3"/>`;
      out += `<text x="${sg.x + 14}" y="${sg.y + 20}" fill="${pal.subText}" font-size="12" font-weight="700">${esc(sg.title)}</text>`;
    }

    // Edges
    for (const e of edges) {
      const a = pos[e.from];
      const b = pos[e.to];
      if (!a || !b) continue;
      const ax = a.x + a.w / 2;
      const ay = a.y + a.h / 2;
      const bx = b.x + b.w / 2;
      const by = b.y + b.h / 2;

      let x1 = ax, y1 = ay, x2 = bx, y2 = by;
      const dx = bx - ax;
      const dy = by - ay;
      if (Math.abs(dx) > Math.abs(dy)) {
        x1 = dx > 0 ? a.x + a.w : a.x;
        x2 = dx > 0 ? b.x : b.x + b.w;
      } else {
        y1 = dy > 0 ? a.y + a.h : a.y;
        y2 = dy > 0 ? b.y : b.y + b.h;
      }
      const dash = e.dashed ? `stroke-dasharray="5,4"` : "";
      const sw = e.thick ? "2.5" : "1.8";
      out += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${pal.nodeAccent}" stroke-width="${sw}" ${dash} marker-end="url(#mmd-arrow)"/>`;
      if (e.label) {
        const mx = (x1 + x2) / 2;
        const my = (y1 + y2) / 2;
        const lw = Math.min(180, e.label.length * 6.5 + 14);
        out += `<rect x="${mx - lw / 2}" y="${my - 10}" width="${lw}" height="20" rx="4" fill="${pal.edgeLabelBg}" stroke="${pal.nodeBorder}" stroke-width="1"/>`;
        out += `<text x="${mx}" y="${my + 4}" text-anchor="middle" fill="${pal.muted}" font-size="10.5" font-weight="600">${esc(e.label)}</text>`;
      }
    }

    // Nodes
    for (const n of nodes) {
      const p = pos[n.id];
      if (!p) continue;
      const rx = n.shape === "circle" ? p.h / 2 : 8;
      out += `<rect x="${p.x}" y="${p.y}" width="${p.w}" height="${p.h}" rx="${rx}" fill="${pal.nodeBg}" stroke="${pal.nodeBorder}" stroke-width="1.5"/>`;
      out += `<rect x="${p.x}" y="${p.y}" width="4" height="${p.h}" rx="2" fill="${pal.nodeAccent}"/>`;
      const lines = wrapLines(n.label, 25).slice(0, 3);
      const startTextY = p.y + p.h / 2 - ((lines.length - 1) * 14) / 2 + 4;
      lines.forEach((ln, idx) => {
        out += `<text x="${p.x + p.w / 2 + 2}" y="${startTextY + idx * 14}" text-anchor="middle" fill="${pal.text}" font-size="11.5" font-weight="600">${esc(ln)}</text>`;
      });
    }

    out += `</svg>`;
    return out;
  }

  function renderSequence(code, isDark) {
    const pal = getPalette(isDark);
    const lines = code.split(/\r?\n/).map(l => l.trim()).filter(l => l && !l.startsWith("%%"));
    const actors = [];
    const actorLabels = {};
    const messages = [];

    function ensureActor(id, label) {
      id = id.trim();
      if (!id) return;
      if (!actors.includes(id)) actors.push(id);
      if (label) actorLabels[id] = cleanLabel(label);
      else if (!actorLabels[id]) actorLabels[id] = id;
    }

    for (let i = 1; i < lines.length; i++) {
      const line = lines[i];
      const partM = line.match(/^(?:participant|actor)\s+([A-Za-z0-9_.\- ]+?)(?:\s+as\s+(.+))?$/i);
      if (partM) {
        ensureActor(partM[1], partM[2] || partM[1]);
        continue;
      }
      const msgM = line.match(/^([^:\->]+?)\s*(-->>|->>|-->|->|-x)\s*([^:]+?):\s*(.+)$/i);
      if (msgM) {
        const from = msgM[1].trim();
        const arrow = msgM[2];
        const to = msgM[3].trim();
        const text = cleanLabel(msgM[4]);
        ensureActor(from);
        ensureActor(to);
        messages.push({ from, to, text, dashed: arrow.startsWith("--") });
        continue;
      }
      const noteM = line.match(/^Note\s+(?:over|right of|left of)\s+([^:]+):\s*(.+)$/i);
      if (noteM) {
        const target = noteM[1].split(",")[0].trim();
        ensureActor(target);
        messages.push({ note: true, from: target, text: cleanLabel(noteM[2]) });
      }
    }

    if (actors.length === 0) return "";
    const colW = 190;
    const padX = 40;
    const topY = 24;
    const boxW = 150;
    const boxH = 40;
    const rowH = 44;
    const svgW = Math.max(580, padX * 2 + actors.length * colW);
    const svgH = topY + boxH + 30 + messages.length * rowH + 40;

    let out = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${svgW} ${svgH}" width="${svgW}" height="${svgH}" style="background:${pal.bg}; border-radius:10px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">`;
    out += `<defs><marker id="seq-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="${pal.nodeAccent}"/></marker></defs>`;

    const actorX = {};
    actors.forEach((a, idx) => {
      const cx = padX + idx * colW + colW / 2;
      actorX[a] = cx;
      out += `<line x1="${cx}" y1="${topY + boxH}" x2="${cx}" y2="${svgH - 20}" stroke="${pal.nodeBorder}" stroke-width="1.5" stroke-dasharray="4,4"/>`;
      out += `<rect x="${cx - boxW / 2}" y="${topY}" width="${boxW}" height="${boxH}" rx="8" fill="${pal.actorBg}" stroke="${pal.nodeAccent}" stroke-width="1.5"/>`;
      out += `<text x="${cx}" y="${topY + 24}" text-anchor="middle" fill="${pal.text}" font-size="12" font-weight="700">${esc(actorLabels[a].slice(0, 22))}</text>`;
    });

    messages.forEach((m, idx) => {
      const y = topY + boxH + 34 + idx * rowH;
      if (m.note) {
        const cx = actorX[m.from] || padX + 100;
        out += `<rect x="${cx - 110}" y="${y - 16}" width="220" height="28" rx="6" fill="${pal.noteBg}" stroke="${pal.noteBorder}" stroke-width="1.2"/>`;
        out += `<text x="${cx}" y="${y + 2}" text-anchor="middle" fill="${pal.text}" font-size="11" font-weight="600">${esc(m.text.slice(0, 36))}</text>`;
      } else {
        const x1 = actorX[m.from];
        const x2 = actorX[m.to];
        if (x1 === undefined || x2 === undefined) return;
        const dash = m.dashed ? `stroke-dasharray="5,4"` : "";
        if (x1 === x2) {
          out += `<path d="M ${x1} ${y - 8} C ${x1 + 45} ${y - 8}, ${x1 + 45} ${y + 10}, ${x1} ${y + 10}" fill="none" stroke="${pal.nodeAccent}" stroke-width="1.6" ${dash} marker-end="url(#seq-arrow)"/>`;
          out += `<text x="${x1 + 50}" y="${y + 4}" fill="${pal.text}" font-size="11">${esc(m.text.slice(0, 34))}</text>`;
        } else {
          out += `<line x1="${x1}" y1="${y}" x2="${x2}" y2="${y}" stroke="${pal.nodeAccent}" stroke-width="1.6" ${dash} marker-end="url(#seq-arrow)"/>`;
          out += `<text x="${(x1 + x2) / 2}" y="${y - 7}" text-anchor="middle" fill="${pal.text}" font-size="11" font-weight="500">${esc(m.text.slice(0, 40))}</text>`;
        }
      }
    });

    out += `</svg>`;
    return out;
  }

  function renderTimelineOrGantt(code, isDark) {
    const pal = getPalette(isDark);
    const lines = code.split(/\r?\n/).map(l => l.trim()).filter(l => l && !l.startsWith("%%"));
    const items = [];
    for (let i = 1; i < lines.length; i++) {
      const l = lines[i];
      if (/^(title|dateFormat|axisFormat|section)\b/i.test(l)) continue;
      items.push(cleanLabel(l));
    }
    if (items.length === 0) return "";
    const rowH = 38;
    const svgW = 680;
    const svgH = 40 + items.length * rowH;
    let out = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${svgW} ${svgH}" width="${svgW}" height="${svgH}" style="background:${pal.bg}; border-radius:10px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">`;
    out += `<line x1="40" y1="20" x2="40" y2="${svgH - 20}" stroke="${pal.nodeAccent}" stroke-width="2"/>`;
    items.forEach((it, idx) => {
      const y = 26 + idx * rowH;
      out += `<circle cx="40" cy="${y + 10}" r="5" fill="${pal.nodeAccent}"/>`;
      out += `<rect x="60" y="${y - 4}" width="${svgW - 84}" height="28" rx="6" fill="${pal.nodeBg}" stroke="${pal.nodeBorder}"/>`;
      out += `<text x="74" y="${y + 14}" fill="${pal.text}" font-size="11.5" font-weight="600">${esc(it.slice(0, 82))}</text>`;
    });
    out += `</svg>`;
    return out;
  }

  window.renderBuiltInMermaidSvg = function (code, isDark) {
    const trimmed = (code || "").trim();
    if (!trimmed) return "";
    if (/^sequenceDiagram\b/i.test(trimmed)) {
      return renderSequence(trimmed, isDark);
    }
    if (/^(gantt|timeline)\b/i.test(trimmed)) {
      return renderTimelineOrGantt(trimmed, isDark);
    }
    return renderFlowchart(trimmed, isDark);
  };
})();
