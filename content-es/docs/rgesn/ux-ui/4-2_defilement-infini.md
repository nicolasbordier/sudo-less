---
weight: 200
title: "4.2 - Ausencia de desplazamiento infinito"
description: "Criterio 4.2 del RGESN: por qué y cómo evitar el desplazamiento infinito y los muros de contenido, en favor de una paginación o de una carga bajo demanda."
icon: "format_list_numbered"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## ¿Muestra el servicio digital únicamente contenidos sin desplazamiento infinito?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.2 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no incluye interacción humano-máquina (IHM) |
| **Perfiles implicados** | Desarrollador, Diseñador, Diseñador UX/UI |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.2/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Los «muros de contenido» forman parte de las estrategias de captación de la atención de algunas plataformas digitales, que contribuyen al aumento de la huella ambiental de los servicios digitales. El objetivo es, por tanto, reducir el diseño de servicios digitales basados en un «muro de contenidos», una lista o un encadenamiento infinito de contenidos, que aumenta el tiempo pasado en la página y, por tanto, el peso de esta y los recursos necesarios.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Evitar el «muro de contenidos», la propuesta infinita o el encadenamiento infinito de contenidos, para reducir el peso de la página utilizada y optimizar la experiencia de usuario.

Establecer una navegación fácil de usar y proporcionada al contexto de uso, en la que el contenido se cargue a petición del usuario (por ejemplo, con un botón «Ver más» que permita continuar la navegación o con una paginación).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si el diseño del servicio digital se basa en una carga bajo demanda del contenido proporcionada al contexto de uso (en particular, un botón «Ver más» para continuar la navegación o una paginación), o si puede mostrarse entero en una pantalla.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**1. Detectar las listas que se cargan al desplazarse.** Abrir la pestaña **Red** de las herramientas de desarrollo y desplazarse por cada lista del servicio (artículos, productos, resultados, muro de noticias) sin hacer ningún clic: cualquier petición que aparezca indica un desplazamiento infinito. En el código, las palabras clave `IntersectionObserver` o `scroll` asociadas a una llamada `fetch` llevan al mismo resultado. Por ejemplo, para un servicio ficticio:

| Lista | Mecanismo actual | Elección |
|---|---|---|
| Artículos del blog | desplazamiento infinito | paginación, 10 por página |
| Muro de noticias | desplazamiento infinito | botón «Ver más» |
| Resultados de búsqueda | 10 resultados y después páginas | sin cambios |
| Menú de las categorías | 8 entradas, cabe en una pantalla | sin cambios |

**2. Elegir entre paginación y «Ver más».** La **paginación**, con una URL por página (`?page=2`), es adecuada para las listas que se consultan por partes: cada página es un enlace real, accesible con el teclado, que se encuentra en el historial. El **botón «Ver más»** es adecuado cuando importa la continuidad de la lectura, como en un muro de noticias. En ambos casos, es un enlace o un botón el que activa la carga, y no la posición de desplazamiento.

**3. Implementar el «Ver más» a partir de la paginación.** El enlace funciona sin JavaScript; el script lo transforma en una carga en la misma página:

```html
<ul id="articles"><!-- 10 articles --></ul>
<a id="ver-mas" href="/articles?page=2">Ver más artículos</a>
```

```js
const enlace = document.querySelector('#ver-mas');
lien.addEventListener('click', async (evenement) => {
  evenement.preventDefault();
  const html = await (await fetch(lien.href)).text();
  const page = new DOMParser().parseFromString(html, 'text/html');
  const nuevos = [...page.querySelectorAll('#articles > li')];
  document.querySelector('#articles').append(...nuevos);
  nuevos[0]?.querySelector('a')?.focus(); // para la navegación con el teclado
  const siguiente = page.querySelector('#ver-mas');
  if (siguiente) lien.href = siguiente.getAttribute('href'); else lien.remove();
});
```

**4. Fijar el número de elementos por página**: 10 por defecto, con la opción de mostrar 25 o 50, como propone la ficha [RWEB 0013](#sources-rweb-greenit).

**5. Documentar en la declaración** cada lista y su mecanismo. Por ejemplo: «Las listas de artículos y de resultados están paginadas (10 elementos por página). El muro de noticias se carga con un botón "Ver más". Ningún contenido se carga al desplazarse.»

{{% /tab %}}
{{% tab tabName="Accesibilidad: más allá del ecodiseño" id="Accessibilité : au-delà de l'écoconception" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

El desplazamiento infinito plantea también un problema de accesibilidad. El contenido que se añade de forma continua impide llegar al pie de página (`Ctrl+Fin` deja de funcionar como se espera). Si solo el desplazamiento con el ratón activa la carga siguiente, un usuario que navega con el teclado ya no puede avanzar, lo que puede constituir un incumplimiento del [criterio WCAG 2.1.1 «Teclado»](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html). Ningún criterio WCAG se refiere al desplazamiento infinito como tal, y las auditorías de accesibilidad suelen pasarlo por alto.

La paginación y el botón «Ver más» se basan en enlaces y botones, accesibles de forma nativa con el teclado y los lectores de pantalla.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Diseñador, Diseñador UX/UI, Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) cubre este criterio con la ficha [**RWEB 0013: «Prefiriendo la paginación al desplazamiento infinito»**](https://rweb.greenit.fr/es/fiches/RWEB_0013-prefiriendo-la-paginacion-al-desplazamiento-infinito): en lugar de cargar indefinidamente una lista de productos o de artículos a medida que se avanza, establecer una paginación clásica asociada a un sistema de filtros eficaz, lo que mejora a la vez el rendimiento, el posicionamiento (SEO) y la conformidad en accesibilidad web. La ficha propone un ejemplo concreto: mostrar 10 elementos por defecto y dejar que el usuario elija mostrar 25, 50 o 100 según su necesidad. Principio de validación que adopta RWEB: el número de listas sin paginación clásica debe ser inferior o igual al 10 % del conjunto de las listas del servicio.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Diseñador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 4.2 en su sección [**7.8 Interacciones**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-8-interactions): «Desterrar el desplazamiento infinito permite validar el criterio 4.2 del marco general de ecodiseño». La guía detalla su mecanismo psicológico: «Hacer scroll es tan sencillo que resulta difícil darse cuenta o detenerse por uno mismo». El desplazamiento infinito suprime el clic hacia la página siguiente, que ofrecía un punto de decisión. La solución recomendada coincide con la del RGESN: «Sustituir en la medida de lo posible el scroll infinito por una acción, como una paginación o un botón "Ver más"».

La guía cita también el desplazamiento infinito como ejemplo de *dark pattern*, al igual que el encadenamiento automático de vídeos o las «rachas» de días consecutivos (Duolingo, Snapchat): un procedimiento diseñado para prolongar el uso y no para responder a una necesidad.

Su [matriz de captología](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (en francés, documento de trabajo, versión 0.1) lo convierte en una pregunta: 30 puntos si el servicio utiliza el desplazamiento infinito, más 30 para un muro cronológico y 60 para un muro ordenado por un algoritmo, y nada más para unos resultados de búsqueda. El total se convierte en una nota de la A a la G.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) coinciden con este criterio en la ficha [**«{{< lang en >}}Design to assist and not to distract{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#design-to-assist-and-not-to-distract): «{{< lang en >}}Avoid design patterns that engage users longer than necessary, such as infinite scroll or disabling standard browser controls and navigation features.{{< /lang >}}» La misma ficha recomienda mostrar solo la información útil para la tarea en curso.

{{% /tab %}}

{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«Validado»**: «Los contenidos auditados de este servicio digital están paginados y no se ha detectado ningún desplazamiento infinito.» La justificación dice qué se ha comprobado y el resultado, que es lo que piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan este criterio como **«Validado»** (evaluación del 28 de mayo de 2024): «Ninguna página ofrece desplazamiento infinito; cuando se presta a ello, tenemos un sistema de paginación.» La fórmula «cuando se presta a ello» deja abierto el caso de las listas no paginadas: el medio de prueba solo las acepta si caben en una pantalla.

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) también lo valida: «Se ofrece una paginación para las listas de contenidos.» Como en el caso de Les e-novateurs, no se da la lista de las páginas comprobadas.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

- el [criterio 4.3](../4-3_parcours-navigation/) (recorrido de navegación): un recorrido corto hace inútil el desplazamiento sin fin;
- el [criterio 6.5](../../frontend/6-5_chargement-ressources/) (carga de los recursos útiles únicamente): la carga bajo demanda, sin desplazamiento infinito;
- el [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): una página que crece sin fin ya no tiene presupuesto;
- el [criterio 4.14](../4-14_dark-patterns/) (procedimientos manipuladores): el desplazamiento infinito sirve a menudo para captar la atención.

{{% /tab %}}
{{< /tabs >}}
