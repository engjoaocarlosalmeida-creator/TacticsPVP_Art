import { app } from "../../scripts/app.js";

app.registerExtension({
    name: "TacticsPvP.ExportConfirmButton",
    async beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name !== "TacticsExportCharacter2D") return;

        const origCreated = nodeType.prototype.onNodeCreated;
        nodeType.prototype.onNodeCreated = function () {
            if (origCreated) origCreated.apply(this, arguments);

            const flagWidget = this.widgets?.find((w) => w.name === "aprovar_exportacao");
            if (flagWidget) {
                flagWidget.value = false;
                flagWidget.draw = () => {};
                flagWidget.computeSize = () => [0, -4];
            }

            let lockUntil = 0;
            const btn = this.addWidget("button", "Aprovar Exportação", null, async () => {
                const now = Date.now();
                if (now < lockUntil) return;
                lockUntil = now + 3000;

                btn.name = "Exportando (aguarde 3s)...";
                this.setDirtyCanvas(true, true);

                try {
                    if (flagWidget) flagWidget.value = true;
                    await fetch("/tactics/export_2d_package",{method:"POST"}).then(r=>r.json()).then(d=>alert(d.message));
                } finally {
                    setTimeout(() => {
                        if (flagWidget) flagWidget.value = false;
                        btn.name = "Aprovar Exportação";
                        this.setDirtyCanvas(true, true);
                    }, 3000);
                }
            });

            this.setSize(this.computeSize());
        };
    },
});
