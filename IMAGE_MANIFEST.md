# MedAI Report - Image Assets Manifest

**Status**: 80 images auto-extracted from notebooks ✓  
**Still Need**: Architecture diagrams, screenshots, logos, and supporting visuals

---

## Images Auto-Extracted from Notebooks ✓

### Chapter 3: Data Understanding

#### Diabetes Dataset (`/assets/notebooks/`)
- ✓ ch03-diabetes-figure-01.png through ch03-diabetes-figure-15.png (15 total)
- Contents: Distribution plots, missing value analysis, feature correlations, statistical summaries, class balance analysis

#### Kidney Disease Dataset (`/assets/notebooks/`)
- ✓ ch03-kidney-figure-01.png through ch03-kidney-figure-03.png (3 total)
- Contents: Data exploration, missing value patterns, anomaly analysis

#### Kidney Training Results (`/assets/models/`)
- ✓ ch05-kidney-training-figure-01.png through ch05-kidney-training-figure-03.png (3 total)
- Contents: Model performance curves, accuracy plots

#### Heart Disease Dataset (`/assets/notebooks/`)
- ✓ ch03-heart-figure-01.png through ch03-heart-figure-20.png (20 total)
- Contents: Feature distributions, categorical analysis, correlation matrices, target variable distribution, encoding transformations

#### Autism DL Data (`/assets/notebooks/`)
- ✓ ch03-autism-dl-figure-01.png through ch03-autism-dl-figure-04.png (4 total)
- Contents: Image preprocessing examples, data augmentation samples

#### Autism Survey Data (`/assets/notebooks/`)
- ✓ ch03-autism-survey-figure-01.png through ch03-autism-survey-figure-23.png (23 total)
- Contents: Feature distributions, categorical breakdowns, survey response patterns, feature correlations

#### Liver Disease (`/assets/models/`)
- ✓ ch05-liver-figure-01.png through ch05-liver-figure-12.png (12 total)
- Contents: Model training curves, feature importance, performance metrics

---

## Images You Still Need to Provide

### Front Matter (`/assets/logos/`)
- [ ] medai-logo-primary.png — Company/project logo (use for title page)
- [ ] medai-logo-secondary.png — Horizontal variant (optional)

### Chapter 1: CRISP-DM (`/assets/diagrams/`)
- [ ] ch01-crispdm-lifecycle.svg — Visual cycle diagram showing 6 phases with arrows
- [ ] ch01-iteration-timeline.svg — Timeline showing 4 project iterations

### Chapter 2: Business Understanding (`/assets/diagrams/`)
- [ ] ch02-stakeholder-map.svg — Diagram mapping 3 stakeholder groups with connections
- [ ] ch02-usecase-overview.svg — Visual of 3 main use cases
- [ ] ch02-risk-matrix.svg — 2×2 matrix with risk severity vs. probability

### Chapter 4: Data Preparation (`/assets/diagrams/`)
- [ ] ch04-preprocessing-pipeline.svg — Flow diagram: Load → Validate → Handle Missing → Outliers → Scale → Encode → Split

### Chapter 6: Deployment (`/assets/diagrams/`)
- [ ] ch06-deployment-architecture.svg — Production environment with load balancer, pods, databases
- [ ] ch06-kubernetes-topology.svg — Kubernetes node/pod/service topology
- [ ] ch06-health-endpoint-response.png — Screenshot of API /health endpoint JSON response

### Chapter 7: App Architecture (`/assets/diagrams/`)
- [ ] ch07-system-layered-architecture.svg — 5-layer diagram: Presentation → Business → Data → AI → Knowledge
- [ ] ch07-request-response-sequence.svg — Sequence diagram showing prediction flow
- [ ] ch07-security-auth-flow.svg — JWT/Auth flow with user login steps

### Chapter 8A: DevOps (`/assets/diagrams/` + `/assets/screenshots/`)
- [ ] ch08-devops-iac-architecture.svg — IaC flow: Terraform → EKS → RDS → Redis
- [ ] ch08-devops-github-actions-pipeline.png — Screenshot of GitHub Actions workflow run
- [ ] ch08-devops-prometheus-targets.png — Prometheus targets/scrape config UI
- [ ] ch08-devops-grafana-dashboard.png — Sample Grafana dashboard showing metrics
- [ ] ch08-devops-elk-logs.png — ELK Stack log viewer interface

### Chapter 8B: MLOps (`/assets/screenshots/` + `/assets/models/`)
- [ ] ch08-mlops-mlflow-experiments.png — MLflow experiment tracking UI
- [ ] ch08-mlops-mlflow-model-registry.png — MLflow model registry showing versions
- [ ] ch08-mlops-drift-monitoring.png — Model performance drift over time chart
- [ ] ch08-mlops-retraining-pipeline.svg — CronJob/retraining workflow diagram

### Chapter 8C: AI-Ops (`/assets/diagrams/` + `/assets/screenshots/`)
- [ ] ch08-aiops-llm-orchestration.svg — LangChain + LLM flow diagram
- [ ] ch08-aiops-rag-pipeline.svg — RAG pipeline: Documents → Embeddings → FAISS → LLM
- [ ] ch08-aiops-neo4j-graph-view.png — Neo4j graph database visualization (disease relationships)
- [ ] ch08-aiops-llm-observability-dashboard.png — LLM metrics dashboard (latency, tokens, cost)

### Appendix: UI & API (`/assets/screenshots/`)
- [ ] app-login-page.png — Application login interface screenshot
- [ ] app-dashboard-overview.png — Main dashboard showing recent predictions
- [ ] app-prediction-result.png — Example prediction result with confidence scores
- [ ] app-chat-specialist.png — Chat interface between patient and specialist
- [ ] api-swagger-docs.png — Swagger API documentation page

---

## File Naming Conventions

All filenames follow this pattern: `{chapter}-{topic}-{descriptor}.{ext}`

**Examples**:
- `ch06-deployment-architecture.svg`
- `ch08-devops-grafana-dashboard.png`
- `app-prediction-result.png`

**Formats Accepted**:
- `.svg` — Vector diagrams (scalable, recommended for architecture)
- `.png` — Screenshots, photos (raster, 96+ DPI recommended)
- `.jpg` — Photos (smaller file size)

**Folder Placement**:
- `diagrams/` — SVG architecture/flow diagrams
- `screenshots/` — PNG/JPG tool UI, dashboards, API responses
- `models/` — Performance charts, training curves (PNG/JPG)
- `notebooks/` — Data exploration figures (PNG from notebooks)
- `logos/` — Brand assets

---

## Quick Reference: What's Ready

```
/assets/
├── notebooks/ (27 extracted)
│   ├── ch03-diabetes-figure-*.png (15)
│   ├── ch03-kidney-figure-*.png (3)
│   ├── ch03-autism-dl-figure-*.png (4)
│   └── ch03-autism-survey-figure-*.png (23)
│
├── models/ (15 extracted)
│   ├── ch05-kidney-training-figure-*.png (3)
│   └── ch05-liver-figure-*.png (12)
│
├── diagrams/ (EMPTY - need SVGs)
├── screenshots/ (EMPTY - need tool/UI screenshots)
├── logos/ (EMPTY - need brand assets)
└── styles/
    └── reference-clean.css ✓
```

---

## Next Steps for You

1. Create **architecture diagrams** (SVG format) for chapters 1, 2, 4, 6, 7, 8
2. Take **screenshots** of your platform UI, API docs, monitoring dashboards
3. Add **logo assets** to `logos/` folder
4. Once images are ready, I can reference them in report chapters with captions

Each image has a designated folder and naming convention — just drop files in and I can auto-link them with Quarto figure syntax!
