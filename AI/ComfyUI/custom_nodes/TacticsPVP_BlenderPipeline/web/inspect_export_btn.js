import { app } from "../../scripts/app.js";

app.registerExtension({
    name: "Tactics.InspectAndExport3D",
    async beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name === "TacticsInspectAndExport3D") {
            const onNodeCreated = nodeType.prototype.onNodeCreated;
            nodeType.prototype.onNodeCreated = function () {
                onNodeCreated?.apply(this, arguments);
                this._lastGlb = "";
                const nw = this.widgets?.find((x) => x.name === "nome_arquivo");
                if (nw && (!nw.value || nw.value === "null")) nw.value = "Aprendiz_M_rigged";

                this.addWidget("button", "CARREGAR NO VISOR 3D", null, async () => {
                    const selected_glb = this.widgets?.find((x) => x.name === "arquivo_existente")?.value || "";
                    const res = await fetch("/tactics/stage_preview_3d", {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ selected_glb, glb_path: this._lastGlb }),
                    });
                    const j = await res.json();
                    if (!j.ok) return alert("Erro: " + j.message);
                    const saveNode = app.graph._nodes.find((n) => n.type === "SaveGLB");
                    if (saveNode?.onExecuted) {
                        saveNode.onExecuted({ "3d": [{ filename: j.filename, subfolder: j.subfolder, type: j.type }] });
                        app.graph.setDirtyCanvas(true, true);
                    }
                });

                this.addWidget("button", "INSPECIONAR ANIMAÇÃO (BLENDER)", null, async () => {
                    const anim = this.widgets?.find((x) => x.name === "animacao_preview")?.value || "Idle";
                    const selected_glb = this.widgets?.find((x) => x.name === "arquivo_existente")?.value || "";
                    const res = await fetch("/tactics/inspect_anim_3d", {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ anim, selected_glb, glb_path: this._lastGlb }),
                    });
                    const j = await res.json();
                    if (!j.ok) alert("Erro: " + j.message);
                });

                this.addWidget("button", "EXPORTAR GLB FINAL", null, async () => {
                    const name = this.widgets?.find((x) => x.name === "nome_arquivo")?.value || "";
                    const selected_glb = this.widgets?.find((x) => x.name === "arquivo_existente")?.value || "";
                    const res = await fetch("/tactics/export_final_3d", {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ name, selected_glb, glb_path: this._lastGlb }),
                    });
                    const j = await res.json();
                    alert(j.ok ? `Exportado com sucesso:\n${j.message}` : `Erro: ${j.message}`);
                });

                                this.setSize(this.computeSize());
                const origExec = this.onExecuted;
                this.onExecuted = function (msg) {
                    origExec?.apply(this, arguments);
                    const rawTxt = Array.isArray(msg?.text) ? String(msg.text ?? "") : String(msg?.text || "");
                    const m = rawTxt.match(/GLB:\s*(.+\.(?:glb|obj))/i);
                    if (m && m[1]) {
                        const full = m[1].trim();
                        this._lastGlb = full;
                        const aw = this.widgets?.find((x) => x.name === "arquivo_existente");
                        if (aw && Array.isArray(aw.options?.values)) {
                            if (!aw.options.values.includes(full)) aw.options.values.unshift(full);
                            aw.value = full;
                        }
                        const nw = this.widgets?.find((x) => x.name === "nome_arquivo");
                        if (nw && full.toLowerCase().endsWith(".glb")) {
                            if (!nw.value || nw.value === "Lutador_F" || nw.value === "Aprendiz_M_rigged" || nw.value === "null") {
                                const stem = full.split(/[\\/]/).pop().replace(/\.glb$/i, "");
                                nw.value = stem;
                            }
                        }
                    }
                };
            };
        }
    },
});


