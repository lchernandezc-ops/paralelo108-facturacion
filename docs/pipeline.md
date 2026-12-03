# Flujo de entrega y despliegue

Propuesta de pipeline para el Sistema de Facturación Energética · Paralelo 108
(actividad de Ingeniería de Software III, diciembre de 2026). Es un diseño: el pipeline
todavía no está implementado.

- Archivo fuente del diagrama: [`pipeline.mmd`](pipeline.mmd)
- Imagen: [`pipeline.png`](pipeline.png)
- Versión editable en Mermaid Live: [abrir el diagrama](https://mermaid.live/edit#pako:eNqNV9tS4zgQ_RVVeJmpSkIcM0BlKbZM4kCGS7LhMuyO50G2lUSDLHlkOdyKf9-WZBs7A-wWlMGt7tbp0xfJz61IxKQ1QK1OpxNwRRUjAzRm-U-BYoIIV5IsMXqElyxllCxzgoK81wv30AxLzAgTyOntBzwSfEGXg4AjpFYkAScxWeCcKS1JsLyLxT33ciW-SZwO0AKzjFTKN1hSHDKSGXuEFoKrMU4oexwgD5bYq_iSPoFvZzd90LIFE_fRCktVGK5Uws5wSFg2QErmxEqjXK7BKMQZzazkHkCklC-_0VitBmiv17NyDmRcpjiCpQFyC6HE_K4S9vetMMVxbAROoZXl4TF4XV1pCs-xXFJegIIgBYS8W76FQimRgOVOwA3rVRToalQ5W2pnaOTffA9a3vnRxL-48rec3d4fo_LPpTefT8_OpkHrR-kaIQ_UnSpFechoBMj1-8LlkBOGIpyEVByEcvvwgB6SXzlNBWIiwrAkOLr1zmcznXCsRIYWNFI0oiI72KaH1iY8HJEMSykYw7GQB9uhXYhEklAFJYMYBs4SjBYEq1yS7ZPrzsOD0XlEac4YkrAryRRaATQM1UF5FQPhccDtv3N_Nv3-KWjNSSoyqoSkAh1TdZKHxlda1B-UX2eBI9gJvAnw9PlH6aGicTgBWmaTmX82ubD0eddX03NNS-RcTYZTI_tkvdt1iFvw7HOD3CPw0i_JnYaK8A1q7UtMl5ZfSDNGWl5Q8wAwhdGs09DYYghbuOUWQ0AAZRxVuxivs0e1gkS5XWcH8pTSFFFQw-CwI41PKqGnuMq66kEZC0nWNMOQlwyty1bTyVYSoy7h6y4gS1JGGkhGgGSnRHKDGY1xE4e7h1LoMWgrlIlQEpRzrJuMIEWSVEB2jFpobHAGscZYDxW7MbS_ljtgLVBGIkl0vUH1NHlsQJo7z0HLIFpciVig6emfQevldd3_rqsFYv0wK1DBRklIg8ZEFldlzAhBGwkClmHMYRtsE1C_AuSlUoQ4xk1EY0D0pSTRT1IMDhW0jdkq5xVO2wWlIlHU6KH1bffv7j8dGXUviprXcoK6T5B13a2AdIWzlY3TVNlbnVT1wV_eO9NkNr_2j7zLRnDHoLtbYbcnQTk2MiLXNLYMFkXQtrkHGlKKPx4g05TIcnYUxWv6pAwvwjym2v7jfCHyk0Q50MRgowhn8KzgFONmmWMJVQfmsW5WbMoeBhOM2zZaQY0C0DWRVcE0s-tW2R3muj_snJNUEZhFWTPTJ8-g7M3m0yNvONFGsXuBTq7PvQvvNYoshY7W7aeB6pgLVsvis5vhXA-7p4KSDEpPsxrX5oDe-uX9NAOK0buJno6uhxXCRrx6SO6VCR9VB_5bOQfsOE4opzCfXsdCu0i6JFhPmEcEXW15168QgyJLSN7_qoXzyeX5tKoI21yiOGhM3evBZfPdoOa3HlpQDkeb7aRmeneq9M5ea0ZqCXFSwPnbfPkKBN3UqgWmhDlgY2uKdZEi2Kw4VGGYXUnCWHOInZohFeU67uZA_a8SAUkEdfwmc5KU3MGvnbhMUX38lDzAINNujTXl2hEHYsG3yWH8Ftxabd0C6qGQkvzONLiQcCPQgZtqdcwWkKG3rgqgHdHQjFgJ57pUFhCArreh1lrhJyAWrmQIrzF_soPXgvFQp3No7gfmnyPzHJrnyC45xRXCgVd0aVIamxXfrvfr6xfCCG8LWX_TZmyex9bSrWttWLqblif1habyyabuxPrfqS1vuN_ZNPlaXyiUT0uT4u4Lh342IgtTOxnVw48yNtgaj8c7Q78NqRd3ZLB19GXf6_XakWBCDracsf7ZcIBND0avLkbjseu7lYu-vzdy-00XxWLn3tyz-_bSXvMJRcpwiWjk932ncjfc7e_39z9EJO4KU9_1h-P9ytQZu96X8bumkPX2vN-eu20grqSlvn5Si7Uuv22fWsR14VeAEfBWG7USIuEQj_XH1LPWCFrm4yYAQdAqv4ZaAX_RynrGXz7yqGU_VECSpzA8yYhimOFJIX75F6XITLM)

```mermaid
---
title: Flujo de entrega y despliegue · Paralelo 108
config:
  theme: default
  markdownAutoWrap: false
  themeVariables:
    fontFamily: Arial
    fontSize: 16px
  flowchart:
    htmlLabels: true
    curve: basis
    wrappingWidth: 700
    nodeSpacing: 30
    rankSpacing: 28
    padding: 10
    subGraphTitleMargin:
      top: 6
      bottom: 14
---
flowchart TD
    subgraph DEV["AMBIENTE#160;DE#160;DESARROLLO"]
        A["1 · Publicación del cambio<br/><i>equipo local con XAMPP y datos ficticios</i><br/><b>Desarrollador</b><br/>commit en la rama feature/HU-xx<br/>y pull request hacia main"]
    end

    REPO[("Repositorio GitHub<br/>paralelo108-facturacion")]

    subgraph CI["PIPELINE#160;AUTOMÁTICO#160;(GitHub#160;Actions)"]
        B["2 · Obtención del código<br/>toma el commit exacto del pull request"]
        C["3 · Construcción<br/>Python 3.14 y pip install -r requirements.txt<br/>revisa las variables contra .env.example"]
        D["4 · Validación<br/>37 pruebas sobre una base temporal<br/>búsqueda de contraseñas o secretos en el código"]
        R1{"¿Todo OK?"}
        E["Revisión del código<br/><b>Revisor de calidad</b><br/>lee el pull request y lo aprueba"]
        R2{"¿Aprobada?"}
        F["5 · Empaquetado<br/>unión a main · etiqueta vX.Y.Z-rc.N<br/>paquete .zip con el hash del commit"]
    end

    subgraph QA["AMBIENTE#160;DE#160;PRUEBAS"]
        G["6 · Entrega<br/><i>servidor de pruebas, base propia y datos ficticios</i><br/><b>Operador</b> instala el paquete candidato<br/><b>Revisor de calidad</b> ejecuta los casos de prueba<br/>y guarda evidencias con fecha, hora y versión"]
        R3{"¿Cumple<br/>criterios?"}
        H{{"APROBACIÓN HUMANA<br/><b>Responsable de la entrega</b><br/>¿autoriza el paso a producción?"}}
    end

    subgraph PROD["AMBIENTE#160;DE#160;PRODUCCIÓN"]
        I["7 · Despliegue<br/><i>servidor de la administración, datos reales y credenciales protegidas</i><br/><b>Operador</b> instala el MISMO paquete probado<br/>con el .env de producción · etiqueta final vX.Y.Z"]
        R4{"¿Prueba<br/>rápida OK?"}
        J["Versión publicada<br/>aviso al equipo en Trello"]
        K["Recuperación<br/><b>Responsable de la entrega</b> decide<br/><b>Operador</b> reinstala la última etiqueta estable<br/>incidente registrado en Trello"]
    end

    X["Corrección · regresa al paso 1<br/>el <b>Desarrollador</b> recibe el reporte<br/>la versión rechazada no avanza"]

    A --> REPO --> B --> C --> D --> R1
    R1 -- Sí --> E --> R2
    R1 -- No --> X
    R2 -- Sí --> F --> G --> R3
    R2 -- No --> X
    R3 -- Sí --> H
    R3 -- No --> X
    H -- Sí --> I --> R4
    H -- No --> X
    R4 -- Sí --> J
    R4 -- No --> K --> X

    classDef decision fill:#FFF4CE,stroke:#B58A00,color:#1F1F1F
    classDef aprobacion fill:#DFF3E3,stroke:#2E7D32,color:#1F1F1F,stroke-width:2px
    classDef falla fill:#FDE2E1,stroke:#C62828,color:#1F1F1F
    classDef ok fill:#E3ECF8,stroke:#1F3A5F,color:#1F1F1F
    class R1,R2,R3,R4 decision
    class H aprobacion
    class X,K falla
    class J ok
```
