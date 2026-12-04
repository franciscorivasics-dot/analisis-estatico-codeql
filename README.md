
## Diagrama de flujo del análisis de seguridad con CodeQL

```mermaid
flowchart TD
    A([Inicio]) --> B[Crear repositorio en GitHub]
    B --> C[Subir archivo app.py]
    C --> D[Agregar archivo codeql.yml]
    D --> E[Ejecutar GitHub Actions]
    E --> F[Descargar codigo del repositorio]
    F --> G[Inicializar CodeQL]
    G --> H[Analizar codigo Python]
    H --> I{¿Se detectan vulnerabilidades?}

    I -->|Si| J[Generar alertas de seguridad]
    J --> K[Interpretar reportes]
    K --> L[Corregir vulnerabilidades]
    L --> M[Guardar cambios en GitHub]
    M --> E

    I -->|No| N[Verificar resultados en Code Scanning]
    N --> O([Fin: codigo seguro])
```
