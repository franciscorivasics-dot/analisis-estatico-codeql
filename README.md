
flowchart TD
    A([Inicio]) --> B[Crear repositorio en GitHub]
    B --> C[Subir archivo app.py]
    C --> D[Configurar archivo codeql.yml]
    D --> E[GitHub Actions inicia el proceso]
    E --> F[Descargar codigo del repositorio]
    F --> G[Inicializar CodeQL]
    G --> H[Analizar codigo Python]
    H --> I{¿Se detectan vulnerabilidades?}
    I -->|Si| J[Generar alertas de seguridad]
    J --> K[Interpretar reportes]
    K --> L[Corregir vulnerabilidades]
    L --> M[Subir cambios a GitHub]
    M --> E
    I -->|No| N[Verificar resultados en Code Scanning]
    N --> O([Fin: codigo corregido])
