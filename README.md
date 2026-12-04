# analisis-estatico-codeql
Análisis estático (SAST) con CodeQL y GitHub Actions sobre sast.py.

## Flujo de trabajo

El workflow .github/workflows/codeql.yml analiza el código en cada push y Pull Request a main y reporta las vulnerabilidades en *Security → Code scanning*.

mermaid
flowchart TD
  subgraph auto["Automático (GitHub Actions)"]
    A["Push o PR<br/>a main"] --> B["Workflow<br/>codeql.yml"]
    B --> C["Análisis<br/>CodeQL"]
    C --> D["Alertas en<br/>Code scanning"]
  end
  subgraph manual["Lo que hace el alumno"]
    E["Corregir en<br/>rama nueva"] --> F["Pull Request<br/>con check CodeQL"]
    F --> G["Merge<br/>a main"]
    G --> H["0 alertas<br/>abiertas"]
  end
  D --> E
