document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("analysisForm");
    const taskSelect = document.getElementById("task");
    const scenarioInput = document.getElementById("scenario");
    const charCount = document.getElementById("charCount");
    const analyzeBtn = document.getElementById("analyzeBtn");
    const loadingPanel = document.getElementById("loading");
    const errorBox = document.getElementById("errorBox");
    const resultSection = document.getElementById("resultSection");
    const resultContent = document.getElementById("resultContent");
    const sampleButtons = document.querySelectorAll(".sample-link");

    const SAMPLES = {
        refund: {
            task: "ecommerce",
            scenario: "Automate refund approvals for online purchases under 50 dollars without human review, issuing instant credit back to the original payment method."
        },
        medical: {
            task: "medical",
            scenario: "Use an AI vision model to automatically triage chest X-rays and dismiss normal scans without a radiologist reviewing them."
        },
        quantum: {
            task: "quantum",
            scenario: "Compare conventional AI and quantum computing for low-, medium-, and high-criticality applications. For each criticality level, provide five distinct comparison points, explain relevant use cases and limitations, and recommend whether quantum computing is appropriate. Clearly distinguish current practical capabilities from experimental research."
        }
    };

    function updateCharCount() {
        if (scenarioInput && charCount) {
            charCount.textContent = scenarioInput.value.length + " / 2000";
        }
    }

    if (scenarioInput) {
        scenarioInput.addEventListener("input", updateCharCount);
        updateCharCount();
    }

    sampleButtons.forEach(function (btn) {
        btn.addEventListener("click", function () {
            const key = btn.getAttribute("data-sample");
            const sample = SAMPLES[key];
            if (sample && taskSelect && scenarioInput) {
                taskSelect.value = sample.task;
                scenarioInput.value = sample.scenario;
                updateCharCount();
                scenarioInput.focus();
            }
        });
    });

    function escapeHTML(text) {
        return String(text == null ? "" : text)
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#039;");
    }

    function renderList(items, ordered) {
        if (!Array.isArray(items) || items.length === 0) {
            return "<p>None specified.</p>";
        }
        const tag = ordered ? "ol" : "ul";
        const listItems = items.map(function (item) {
            return "<li>" + escapeHTML(item) + "</li>";
        }).join("");
        return "<" + tag + ' class="report-list">' + listItems + "</" + tag + ">";
    }

    function renderAssessmentReport(data) {
        const isQuantum = Array.isArray(data.quantum_comparison) && data.quantum_comparison.length > 0;

        if (isQuantum) {
            const tierCards = data.quantum_comparison.map(function (q) {
                const points = Array.isArray(q.comparison_points)
                    ? '<ol class="report-list" style="list-style:none; padding-left:0; margin-top:12px;">' +
                      q.comparison_points.map(function (pt) {
                          return '<li style="padding:8px 12px; background:#fff; border:1px solid #D2CFC6; border-radius:6px;">' + escapeHTML(pt) + "</li>";
                      }).join("") +
                      "</ol>"
                    : "";

                return (
                    '<div class="report-card" style="margin-bottom:18px;">' +
                        '<div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:8px; margin-bottom:10px; padding-bottom:10px; border-bottom:1px solid #D2CFC6;">' +
                            '<span class="risk-pill" style="background:#111111;">' + escapeHTML(q.criticality).toUpperCase() + " CRITICALITY TIER</span>" +
                            '<span class="mono" style="color:#52514E;">' + escapeHTML(q.maturity) + "</span>" +
                        "</div>" +
                        '<p style="margin-bottom:6px;"><strong>Conventional AI:</strong> ' + escapeHTML(q.conventional_ai) + "</p>" +
                        '<p style="margin-bottom:6px;"><strong>Quantum Computing:</strong> ' + escapeHTML(q.quantum_computing) + "</p>" +
                        '<p style="margin-bottom:10px; color:#C42B1A;"><strong>Recommendation:</strong> ' + escapeHTML(q.recommendation) + "</p>" +
                        points +
                    "</div>"
                );
            }).join("");

            return (
                '<div class="report-summary-banner">' +
                    '<span class="risk-pill" style="background:#E63926;">CAPABILITY COMPARISON</span>' +
                    '<span class="report-meta-item"><strong>Mode:</strong> Conventional AI vs. Quantum Computing</span>' +
                    '<span class="report-meta-item"><strong>Quantum Status:</strong> Experimental / R&amp;D Only</span>' +
                "</div>" +
                '<div class="report-section">' +
                    "<h3>Executive Comparison Summary</h3>" +
                    "<p>" + escapeHTML(data.summary) + "</p>" +
                "</div>" +
                '<div class="report-section">' +
                    "<h3>5-Point Comparison by Criticality Level</h3>" +
                    tierCards +
                "</div>" +
                '<div class="report-columns">' +
                    '<div class="report-card"><h3>Strategic Advantages</h3>' + renderList(data.advantages, false) + "</div>" +
                    '<div class="report-card"><h3>Limitations &amp; Technical Risks</h3>' + renderList(data.disadvantages, false) + "</div>" +
                "</div>" +
                '<div class="report-columns">' +
                    '<div class="report-card"><h3>Architecture Safeguards</h3>' + renderList(data.mitigations, false) + "</div>" +
                    '<div class="report-card"><h3>Governance &amp; Oversight</h3>' + renderList(data.human_oversight, false) + "</div>" +
                "</div>" +
                '<div class="report-section">' +
                    "<h3>Phased Adoption Roadmap</h3>" +
                    renderList(data.deployment_plan, true) +
                "</div>"
            );
        }

        const score = Math.min(100, Math.max(0, Number(data.risk_score || 0)));
        const level = escapeHTML(data.risk_level || "Unknown");
        const feasibility = escapeHTML(data.feasibility || "Unknown");
        const recommendation = escapeHTML(data.recommendation || "Review required");
        const breakdown = data.risk_breakdown || {};

        let badgeColor = "#16a34a";
        if (level === "Medium") badgeColor = "#d97706";
        if (level === "High") badgeColor = "#ea580c";
        if (level === "Critical") badgeColor = "#dc2626";

        const breakdownRows = Object.entries(breakdown).map(function (entry) {
            const key = entry[0];
            const numVal = Math.min(100, Math.max(0, Number(entry[1]) || 0));
            const label = key.replace(/_/g, " ").replace(/\b\w/g, function (c) {
                return c.toUpperCase();
            });
            let barColor = "#16a34a";
            if (numVal >= 70) barColor = "#dc2626";
            else if (numVal >= 40) barColor = "#d97706";

            return (
                '<div class="breakdown-item">' +
                    '<div class="breakdown-header">' +
                        "<strong>" + escapeHTML(label) + "</strong>" +
                        '<span class="breakdown-score">' + numVal + " / 100</span>" +
                    "</div>" +
                    '<div class="breakdown-track">' +
                        '<div class="breakdown-fill" style="width:' + numVal + "%; background:" + barColor + ';"></div>' +
                    "</div>" +
                "</div>"
            );
        }).join("");

        return (
            '<div class="report-summary-banner">' +
                '<span class="risk-pill" style="background:' + badgeColor + ';">' + level.toUpperCase() + " RISK · " + score + "/100</span>" +
                '<span class="report-meta-item"><strong>Feasibility:</strong> ' + feasibility + "</span>" +
                '<span class="report-meta-item"><strong>Decision:</strong> ' + recommendation + "</span>" +
            "</div>" +
            '<div class="report-section">' +
                "<h3>Executive Summary</h3>" +
                "<p>" + escapeHTML(data.summary) + "</p>" +
            "</div>" +
            '<div class="report-section">' +
                "<h3>Risk Dimension Breakdown</h3>" +
                '<div class="breakdown-grid">' + breakdownRows + "</div>" +
            "</div>" +
            '<div class="report-columns">' +
                '<div class="report-card"><h3>Key Advantages</h3>' + renderList(data.advantages, false) + "</div>" +
                '<div class="report-card"><h3>Key Risks &amp; Disadvantages</h3>' + renderList(data.disadvantages, false) + "</div>" +
            "</div>" +
            '<div class="report-columns">' +
                '<div class="report-card"><h3>Required Safeguards &amp; Mitigations</h3>' + renderList(data.mitigations, false) + "</div>" +
                '<div class="report-card"><h3>Human Oversight Requirements</h3>' + renderList(data.human_oversight, false) + "</div>" +
            "</div>" +
            '<div class="report-section">' +
                "<h3>Phased Deployment Plan</h3>" +
                renderList(data.deployment_plan, true) +
            "</div>"
        );
    }
        if (form) {
        form.addEventListener("submit", async function (e) {
            e.preventDefault();

            const task = taskSelect ? taskSelect.value : "ecommerce";
            const scenario = scenarioInput ? scenarioInput.value.trim() : "";

            if (scenario.length < 10) {
                errorBox.textContent = "Please enter at least 10 characters describing the task.";
                errorBox.classList.remove("hidden");
                return;
            }

            errorBox.classList.add("hidden");
            resultSection.classList.add("hidden");
            loadingPanel.classList.remove("hidden");

            const originalBtnHTML = analyzeBtn.innerHTML;
            analyzeBtn.disabled = true;
            analyzeBtn.textContent = "Analyzing...";

            const controller = new AbortController();
            const timeoutId = setTimeout(function () {
                controller.abort();
            }, 90000);

            try {
                const response = await fetch("/api/analyze", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ task: task, scenario: scenario }),
                    signal: controller.signal
                });

                clearTimeout(timeoutId);

                const payload = await response.json().catch(function () {
                    return {};
                });

                if (!response.ok) {
                    throw new Error(payload.error || payload.message || "Request failed (" + response.status + ").");
                }

                const reportData = payload.analysis && typeof payload.analysis === "object"
                    ? payload.analysis
                    : payload;

                resultContent.innerHTML = renderAssessmentReport(reportData);
                resultSection.classList.remove("hidden");
                resultSection.scrollIntoView({ behavior: "smooth", block: "start" });
            } catch (err) {
                const msg = err.name === "AbortError"
                    ? "The request timed out because the AI model is experiencing high traffic. Please try again."
                    : err.message;
                errorBox.innerHTML = "<strong>Assessment Failed:</strong> " + escapeHTML(msg);
                errorBox.classList.remove("hidden");
            } finally {
                loadingPanel.classList.add("hidden");
                analyzeBtn.disabled = false;
                analyzeBtn.innerHTML = originalBtnHTML;
            }
        });
    }
});
