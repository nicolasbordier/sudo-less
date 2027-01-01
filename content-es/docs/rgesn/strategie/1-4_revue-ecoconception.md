---
weight: 400
title: "1.4 - Revisión de ecodiseño"
description: "Criterio 1.4 del RGESN: cómo establecer revisiones periódicas y herramientas de medición para comprobar a lo largo del tiempo que se respeta el proceso de ecodiseño."
icon: "checklist"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## ¿Realiza el servicio digital revisiones periódicas para asegurarse de que respeta su proceso de ecodiseño?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Estrategia |
| **Criterio** | 1.4 |
| **Fase** | Todas las fases |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable de RSE/sostenibilidad digital, Responsable de TI, Desarrollador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.4/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Según el contexto, un **servicio digital puede evolucionar**: un equipo que cambia, usuarios que añaden contenido, procesamientos cada vez más exigentes, etc.

Para velar por que el proceso de ecodiseño perdure, es importante **realizar una revisión de forma periódica**.

Además, la **publicación de una declaración de ecodiseño** contribuye a una mayor transparencia sobre el desempeño ambiental de los servicios digitales para los usuarios y las partes interesadas.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

**Realizar una revisión, autoevaluación o auditoría periódica, aplicando este marco**. Además, realizar **auditorías de rendimiento** y **pruebas de carga** en la aplicación / componente / microservicio, identificando los cuellos de botella (bottlenecks), los recursos utilizados, etc. La frecuencia de estos procedimientos deberá adaptarse al tamaño y a la naturaleza del servicio digital.

Después, hay que dar cuenta de esta (auto)evaluación en una declaración de ecodiseño, que deberá actualizarse periódicamente, al menos con cada cambio significativo del servicio. La **declaración de ecodiseño** deberá también **indicar las acciones previstas para mejorar el desempeño ambiental** del servicio.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Para validar este criterio, conviene **poner en marcha una revisión o autoevaluación periódica que aplique este marco** y **dar cuenta de ella en la declaración de ecodiseño** del servicio. También deberán realizarse **auditorías de rendimiento** y **pruebas de carga** periódicas.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="6" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de TI, Desarrollador

**1. Fijar el ritmo.** El criterio no fija ninguna frecuencia. Un ritmo habitual: una autoevaluación completa del RGESN cada año y con cada cambio significativo (rediseño, funcionalidad importante, cambio de proveedor de alojamiento), y mediciones automáticas en cada puesta en producción. En un sistema de información con numerosos servicios, el [diagnóstico rápido EROOM](https://boavizta.org/en/eroom/quick-diagnosis) de Boavizta (16 preguntas, de 10 a 15 minutos por servicio) ayuda a elegir cuáles revisar primero, antes de la autoevaluación completa.

**2. Automatizar la auditoría de rendimiento** en algunos recorridos representativos, los más consultados y los más pesados. Las aserciones de Lighthouse CI del [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/) bloquean una versión que supera el presupuesto. Para detectar también la deriva debida a los contenidos añadidos entre dos versiones, lanzar las mismas mediciones cada semana. Con GitHub Actions:

```yaml
on:
  release:
    types: [published]   # en cada puesta en producción
  schedule:
    - cron: "0 6 * * 1"  # y cada lunes a las 6 h UTC
```

**3. Añadir una prueba de carga**, que el criterio también exige. Con [k6](https://grafana.com/docs/k6/latest/) (Grafana Labs, código abierto), el escenario se escribe en JavaScript, con umbrales que hacen fallar la prueba:

```js
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '1m', target: 50 },  // subida a 50 usuarios simultáneos
    { duration: '3m', target: 50 },
    { duration: '1m', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'],  // 95 % de las respuestas en menos de 500 ms
    http_req_failed: ['rate<0.01'],    // menos del 1 % de errores
  },
};

export default function () {
  const res = http.get(`${__ENV.BASE_URL}/carte`);
  check(res, { 'statut 200': (r) => r.status === 200 });
  sleep(1);
}
```

```sh
K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=charge-2026-10.html \
  k6 run -e BASE_URL=https://staging.example.com carga.js
```

El informe HTML exportado deja constancia de cada revisión. El número de usuarios simultáneos se deduce del pico registrado por la analítica web, no de una cifra arbitraria. La prueba se ejecuta en un entorno de preproducción; en producción, hay que avisar antes al proveedor de alojamiento.

**4. Encontrar el cuello de botella.** Durante la prueba, anotar el procesador y la memoria de cada contenedor (`docker stats`) o la potencia por proceso con Scaphandre (pestaña [«Aplicación backend (API, batch…)»](#complement-application-backend-api-batch)). El primer recurso que se satura señala la siguiente optimización: consulta SQL lenta, falta de caché de servidor ([criterio 7.1](../../backend/7-1_cache-serveur/)), procesamiento que conviene aplazar.

**5. Documentar** en la declaración de ecodiseño: la fecha de la revisión y la puntuación RGESN, los recorridos medidos y sus resultados, el escenario de carga y el cuello de botella identificado, y después las acciones previstas, como pide la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del criterio. Las plantillas están en la pestaña [«Declaración de ecodiseño»](#complement-declaration-decoconception).

{{% /tab %}}

{{% tab tabName="Sitio web" id="Site Web" %}}

Perfiles implicados: Desarrollador, Responsable de TI

El capítulo «**Evaluar el impacto del recorrido del usuario**» de la página [Evaluar y medir](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/3-assessing-and-measuring) de la guía de **Designers Éthiques** explica cómo evaluar periódicamente la huella de un sitio con [`GreenIT-Analysis`](https://github.com/cnumr/GreenIT-Analysis) ([Chrome](https://chromewebstore.google.com/detail/greenit-analysis/mofbfhffeklkbebfclfaiifefjflcpad?pli=1), [Firefox](https://addons.mozilla.org/en-US/firefox/addon/greenit-analysis/)), la extensión del [Collectif GreenIT](https://collectif.greenit.fr/index_en.html).

Integrada en las herramientas de desarrollo, calcula la puntuación **EcoIndex** de la página a partir de tres mediciones: la **complejidad del DOM**, el **peso transferido** y el **número de peticiones**. Da una nota sobre 100, una letra de la A a la G y una estimación del agua consumida y de los gases de efecto invernadero emitidos. Como funciona en el navegador, también mide un **recorrido tras una autenticación**. Para conocer el algoritmo en detalle: [{{< lang fr >}}Sous le capot de la mesure{{< /lang >}} (Pierrick Crepy, en francés, 2021)](https://blog.octo.com/sous-le-capot-de-la-mesure-ecoindex). La [insignia EcoIndex](https://github.com/cnumr/ecoindex_badge) del Collectif Numérique Responsable muestra esta puntuación en la propia página, almacenada en caché 7 días, con un enlace al detalle de la medición; añade una petición a un servicio de terceros cada vez que se muestra.

Antes incluso de escribir código, el plugin de Figma [EcoSimulateur](https://www.figma.com/community/plugin/1430170108116488365/ecosimulateur) (Adveris) predice la puntuación EcoIndex de una maqueta.

Para automatizar la revisión:

- [EcoIndex CLI](https://github.com/cnumr/EcoIndex_python/tree/main/projects/ecoindex_cli), del [Collectif Numérique Responsable](https://github.com/cnumr), calcula la misma puntuación en línea de comandos con una lista de URL, el sitemap o todo el sitio, con una exportación CSV o JSON: compararla con el presupuesto corresponde a un script de la CI;
- [EcoSonar](https://github.com/green-code-initiative/EcoSonar), de la [Green Code Initiative](https://www.greencodeinitiative.org/), combina EcoIndex, Lighthouse y el validador del W3C con un **análisis estático del código** en SonarQube: una buena opción para un equipo que ya lo utiliza;
- [Fruggr](https://www.fruggr.io/en/), de [Digital4Better](https://digital4better.com/), solución **de pago**, mide la huella mediante un **análisis del ciclo de vida** de todo el sistema, más amplio que el EcoIndex ([Carenews](https://www.carenews.com/carenews-pro/news/fruggr-la-tech-au-service-de-la-reduction-de-l-impact-numerique), en francés);
- [**Lighthouse CI**](https://github.com/GoogleChrome/lighthouse-ci) hace fallar un build que supera un **presupuesto de rendimiento**. Lighthouse mide la experiencia percibida, no directamente el impacto ambiental, pero ambos están correlacionados;
- las [**Core Web Vitals**](https://web.dev/articles/vitals) (LCP, INP, CLS) se siguen como **datos de campo**, procedentes de los visitantes reales, en la [Search Console](https://support.google.com/webmasters/answer/9205520): útil para detectar una deriva progresiva.

{{% /tab %}}

{{% tab tabName="Aplicación móvil" id="Application mobile" %}}

Perfiles implicados: Desarrollador

El peso de una página no basta para una aplicación nativa: hay que medir el **consumo real en el dispositivo** (procesador, batería, red).

[Greenspector](https://greenspector.com/en/consulting/software-ecodesign/), empresa de software francesa, mide las aplicaciones en smartphones y tabletas reales. Clasifica [14 criterios del RGESN entre los que «se basan en la medición»](https://greenspector.com/ressources/blog/greenspector-studio-et-rgesn/) (en francés), entre ellos el 1.4. Su herramienta Greenspector Studio automatiza recorridos representativos, sigue un **presupuesto de rendimiento a lo largo del tiempo** y se integra en CI/CD.

Sin banco de medición, hay herramientas gratuitas que miden una **unidad funcional** repetible en cada sprint:

- [Maestro](https://maestro.dev/) ([código abierto](https://github.com/mobile-dev-inc/maestro)) automatiza un recorrido, por ejemplo «añadir un artículo a la cesta», en un emulador o un dispositivo real;
- [Proxyman](https://proxyman.com/) captura el tráfico HTTP de este recorrido para cuantificar su volumen;
- [Flashlight](https://flashlight.dev/) ([código abierto](https://github.com/bamlab/flashlight)) mide el procesador, la memoria y la fluidez en Android, [reproduciendo los recorridos de Maestro](https://docs.flashlight.dev/test/maestro/);
- en iOS, [py-ios-device](https://github.com/YueChen-C/py-ios-device) recupera estas métricas en línea de comandos, pero se basa en un protocolo privado de Apple obtenido por ingeniería inversa: conviene probarlo antes de depender de él.

Los perfiladores de [Android Studio](https://developer.android.com/studio/profile/power-profiler) y de [Xcode](https://developer.apple.com/documentation/Xcode/measuring-your-app-s-power-use-with-power-profiler) sirven para investigar una regresión, a mano.

Para una aplicación publicada:

- [Android Vitals](https://developer.android.com/google/play/vitals) (Play Console) informa desde los dispositivos reales de los **wake locks parciales excesivos**: [2 horas acumuladas o más en 24 horas](https://developer.android.com/google/play/vitals/excessive-wakelock), con la aplicación en segundo plano. Desde el 1 de marzo de 2026, una aplicación en la que el 5 % de las sesiones supera este umbral puede mostrar una advertencia de consumo de batería en la Play Store ([BleepingComputer](https://www.bleepingcomputer.com/news/security/google-to-flag-android-apps-with-excessive-battery-use-on-the-play-store/));
- el [informe previo al lanzamiento](https://support.google.com/googleplay/android-developer/answer/9842757) prueba cada build en dispositivos reales antes de la puesta en producción;
- [MetricKit](https://developer.apple.com/documentation/MetricKit) informa cada día, en iOS, de métricas de procesador, memoria, red e **impacto energético**.

Para revisar el propio código, las extensiones de SonarQube [creedengo](https://github.com/green-code-initiative/creedengo-rules-specifications/blob/main/RULES.md) señalan en cada análisis una parte de los defectos del catálogo [Best Practices Mobile](https://github.com/cnumr/best-practices-mobile) del CNUMR: bloqueos de reposo prolongados (regla GCI508), sensores o localización que nunca se detienen (véase el [criterio 6.6](../../frontend/6-6_capteurs-terminaux/)).

{{% /tab %}}

{{% tab tabName="Aplicación backend (API, batch…)" id="Application Backend (API, batch …)" %}}

Perfiles implicados: Desarrollador

Para una API o un procesamiento por lotes, hay que medir el consumo **a nivel del proceso**, no solo de la máquina.

[Scaphandre](https://github.com/hubblo-org/scaphandre), agente de código abierto de [Hubblo](https://hubblo.org/), mide en tiempo real la potencia consumida por la máquina y por **cada proceso**, en un servidor físico, una VM o Kubernetes. Exportado a Prometheus y Grafana, transforma la revisión puntual en **vigilancia continua**. [PowerAPI](https://powerapi.org/) (Inria, Universidad de Lille), framework de Python de código abierto, estima de la misma manera el consumo de un proceso, un contenedor o una VM a partir de los contadores del procesador, sin vatímetro.

[GreenFrame](https://greenframe.io/) ([CLI de código abierto](https://github.com/marmelab/greenframe-cli), de [Marmelab](https://marmelab.com/)) mide **antes de la puesta en producción**: arranca la pila en contenedores Docker, reproduce un escenario y estima el consumo en Wh. En la CI, puede bloquear una pull request que supere un **umbral de emisiones**.

{{% /tab %}}

{{% tab tabName="Infraestructura / Arquitectura" id="Infrastructure / Architecture" %}}

Perfiles implicados: Responsable de TI

Para una revisión periódica de la infraestructura:

- [Boavizta](https://boavizta.org/en), grupo de trabajo abierto, proporciona una API ([Boaviztapi](https://boavizta.org/en/blog/empreinte-de-la-fabrication-d-un-serveur)) que estima mediante **análisis del ciclo de vida** la huella de fabricación y de uso de un servidor o de una instancia en la nube. [Cloud Scanner](https://www.sfeir.dev/cloud/surveillez-limpact-environnemental-de-vos-instances-ec2-avec-cloud-scanner-de-boavizta/) (en francés) la aplica a las instancias AWS EC2, y [Datavizta](https://dataviz.boavizta.org/) compara equipos antes de elegirlos;
- [Cloud Carbon Footprint](https://www.cloudcarbonfootprint.org/) (Thoughtworks, código abierto) estima las emisiones a partir de la facturación, con una visión **multinube** (AWS, Azure, GCP);
- los paneles de los proveedores de nube, [AWS](https://aws.amazon.com/sustainability/tools/console/), [Google Cloud](https://cloud.google.com/carbon-footprint) y [Azure](https://learn.microsoft.com/es-es/azure/carbon-optimization/overview), son prácticos para una revisión rápida, pero menos precisos que Boavizta para decidir entre dos opciones técnicas;
- entre los proveedores europeos, [OVHcloud Impact Tracker](https://www.ovhcloud.com/es-es/about-us/environmental-impact-tracker/) (alcances 1 a 3) y la [calculadora de Scaleway](https://www.scaleway.com/en/environmental-footprint-calculator/) (carbono **y** agua, método de la ADEME) detallan la huella por producto. [Infomaniak](https://www.infomaniak.com/en/ecology) la muestra en la factura.

{{% /tab %}}

{{% tab tabName="Declaración de ecodiseño" id="Déclaration d'écoconception" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital

La declaración de ecodiseño sirve de prueba para este criterio (revisión documentada) y para el [criterio 1.5](../1-5_objectifs-environnementaux/) (objetivos seguidos a lo largo del tiempo). La Arcep y la Arcom, los reguladores franceses de las comunicaciones electrónicas y del audiovisual, ofrecen **plantillas oficiales**, en inglés salvo indicación contraria:

- **sin cálculo de puntuación**: [Word](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.docx), [OpenDocument](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.odt), [HTML](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.html) o [texto sin formato](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.txt), o las hojas de cálculo sin puntuación, solo en francés ([xlsx](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_outil_declaration_ecoconception_sans_score.xlsx), [ods](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_outil_declaration_ecoconception_sans_score.ods));
- **con cálculo automático de la puntuación**: [hoja de cálculo Excel](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.xlsx) u [OpenDocument](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.ods).

La extensión de navegador [NumEcoDiag](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/numecodiag/) (MiNumEco, en francés) guía la autoevaluación sobre los criterios del RGESN y genera una exportación que se puede integrar en la declaración.

En la hoja de cálculo con puntuación, cada criterio se marca, familia por familia, como conforme, no conforme o no aplicable. La hoja de la puntuación de avance calcula entonces una puntuación ponderada:

```
Score = [ (criterios Prioritarios validados × 1,5) + (criterios Recomendados validados × 1,25) + (criterios Moderados validados × 1) ]
        ÷ [ (criterios Prioritarios aplicables × 1,5) + (criterios Recomendados aplicables × 1,25) + (criterios Moderados aplicables × 1) ]
        × 100
```

Un criterio «Prioritario», como el 1.4, pesa por tanto más que un criterio «Moderado». La exportación en PDF de la hoja de cálculo genera una declaración de 14 páginas lista para publicar, con el historial de las puntuaciones de las evaluaciones anteriores: suficiente para mostrar la revisión periódica de una versión a otra.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable de TI

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C coinciden con este criterio en dos recomendaciones:

- [**«{{< lang en >}}Implement continuous improvement procedures{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#implement-continuous-improvement-procedures): indicar, con cada evolución, qué cambia, por qué y si mejora el impacto ambiental; revisar periódicamente todas las funcionalidades para decidir si se mantienen, se modifican o se retiran según su impacto;
- [**«{{< lang en >}}Ensure transparent sustainability reporting{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-transparent-sustainability-reporting): publicar al menos una vez al año un informe de impacto que compare los resultados con los anteriores y con los objetivos, sin doble contabilidad ni selección interesada de los datos. Para un servicio, la declaración de ecodiseño cumple esta función.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[Territoires en Transitions](https://beta.gouv.fr/startups/territoires-en-transitions.html) (beta.gouv.fr, ADEME) integra la revisión en el ritmo de desarrollo: «**Todas las páginas se prueban al final de cada sprint (cada 2 semanas) para seguir la evolución del producto**», con el peso de la página, el número de peticiones y de elementos del DOM e indicadores de velocidad ([casos prácticos del RGESN](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/)).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) activan la revisión en cada puesta en producción: unas pruebas de [Playwright](https://playwright.dev/) comprueban las páginas principales y después se exige una puntuación **EcoIndex** superior a 50 en la página de inicio, en un artículo nuevo y en la lista de artículos.

Por el contrario, la [auditoría de Extia para Vamos](https://www.extia-group.com/fr-fr/blog/audit-d-ecoconception-d-un-service-numerique-existant-l-exemple-de-vamos-1) (en francés) es una **auditoría puntual**: un buen punto de partida para priorizar las acciones, pero que no valida el criterio si no va seguida de una revisión periódica.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable de TI

- el [criterio 1.3](../1-3_referent-ecoconception/) (referente de ecodiseño): la persona que organiza las revisiones;
- el [criterio 1.5](../1-5_objectifs-environnementaux/) (objetivos ambientales): cada revisión mide la distancia respecto a los objetivos;
- el [criterio 2.6](../../specifications/2-6_revue-conception-code/) (revisión de diseño y de código): la revisión técnica, a medida que avanza el desarrollo;
- el [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): indicadores sencillos que se registran en cada revisión.

{{% /tab %}}
{{< /tabs >}}

