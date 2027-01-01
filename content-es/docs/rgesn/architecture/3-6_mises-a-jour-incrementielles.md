---
weight: 600
title: "3.6 - Actualizaciones incrementales"
description: "Criterio 3.6 del RGESN: por qué y cómo ofrecer actualizaciones incrementales en lugar de reemplazar todo el código del servicio en cada actualización."
icon: "difference"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Ofrece el servicio digital actualizaciones incrementales, para no reemplazar todo el código en cada actualización?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Arquitectura |
| **Criterio** | 3.6 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no ofrece actualizaciones |
| **Perfiles implicados** | Arquitecto de software, Responsable del proyecto, Responsable de calidad, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.6/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

La actualización de las aplicaciones puede consumir muchos datos si se actualiza todo el código del servicio digital. Este criterio busca reducir drásticamente la cantidad de datos necesaria para una actualización. Esto implica limitar las actualizaciones a los añadidos incrementales.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Dar preferencia a las actualizaciones incrementales (solo se transfieren los datos modificados) o a la separación del código binario en pequeñas entidades que solo se descargan si su código ha cambiado. El objetivo es no reemplazar todo el código del programa cada vez que se entrega una actualización.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Hay que utilizar, cuando sea posible, un mecanismo de actualización que no requiera reemplazar todo el código del programa en cada actualización. En su caso, es posible ofrecer una actualización completa del código del programa para las funcionalidades de «reinicialización» o «autorreparación». El criterio se valida si se da preferencia a las actualizaciones incrementales para el servicio digital, aparte de las funcionalidades de «reinicialización» y «autorreparación».

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de software, Responsable de calidad

**1. Medir lo que una actualización obliga a volver a descargar.** En un servicio web, un visitante que vuelve solo descarga de nuevo los archivos cuya dirección ha cambiado, si su nombre contiene una huella de su contenido (`app.33cc.js`) y si se guardan en caché mucho tiempo ([criterio 6.2](../../frontend/6-2_cache-navigateur/)). Comparar los archivos producidos por dos versiones sucesivas da el tamaño del diferencial:

```sh
(cd v1/dist && find . -type f -exec sha256sum {} + | sort) > v1.txt
(cd v2/dist && find . -type f -exec sha256sum {} + | sort) > v2.txt
comm -13 v1.txt v2.txt | awk '{ print $2 }' | (cd v2/dist && xargs du -cb) | tail -1
```

La última línea da el total, en bytes antes de la compresión, de los archivos nuevos o modificados, que hay que comparar con el peso de `v2/dist`. Si una pequeña corrección cambia casi todos los archivos, la causa suele ser un archivo único que reúne todo el código: separar las dependencias, que cambian pocas veces, del código de la aplicación con la opción de división (*chunks*) del bundler.

**2. Ordenar las capas de las imágenes de contenedor.** Una imagen ([Docker](https://docs.docker.com/build/cache/), OCI) es una pila de capas inmutables, cada una identificada por una suma de comprobación: solo las capas modificadas se reconstruyen, se envían al registro y se vuelven a descargar en los servidores. Colocarlas de la menos a la más modificada:

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
```

Una modificación del código solo reconstruye y transfiere la última capa; las dependencias solo se reinstalan si cambia `requirements.txt`. En un servidor que ya ejecuta la versión anterior, `docker pull` solo descarga las capas ausentes («Pull complete»): si lo están todas en cada versión, hay que revisar el orden.

**3. Dividir las aplicaciones instaladas**, en móvil con los mecanismos de las tiendas ([«Actualizaciones de aplicaciones (móvil)»](#complement-mises-a-jour-applicatives-mobile)), en los puestos de trabajo con un diferencial binario ([«Actualizaciones de software»](#complement-mises-a-jour-logicielles-navigateurs-desktop)).

**4. Reservar la descarga completa para la reinicialización**, única excepción que admite el medio de prueba: una función explícita de «reiniciar» o «reparar», que vacía la caché o lo reinstala todo, y nunca el comportamiento por defecto de una actualización.

**5. Documentar** en la declaración de ecodiseño el mecanismo elegido para cada canal (web, contenedores, móvil, puesto de trabajo) y la parte que se volvió a descargar en la última versión. Por ejemplo, para un servicio ficticio: «la versión 2.5 obligó a volver a descargar 180 KB de 1,2 MB, es decir, el 15 %».

{{% /tab %}}

{{% tab tabName="Actualizaciones de aplicaciones (móvil)" id="Mises à jour applicatives (mobile)" %}}

Perfiles implicados: Arquitecto de software, Responsable del proyecto

Las dos principales tiendas de aplicaciones móviles han desarrollado cada una un mecanismo de división del binario que ilustra de forma concreta la «separación del código binario en pequeñas entidades» que pide el criterio:

- **Android**: el formato [Android App Bundle](https://developer.android.com/guide/app-bundle), obligatorio para las nuevas aplicaciones publicadas en Google Play desde agosto de 2021, permite a Google Play servir a cada aparato un APK limitado a su procesador, a su densidad de pantalla y a su idioma; [Play Feature Delivery](https://developer.android.com/guide/playcore/feature-delivery) solo descarga algunos módulos bajo demanda. Para una actualización, Google Play solo envía un parche entre la versión instalada y la nueva. Desde el parche archivo por archivo introducido en 2016, una actualización pesa de media un **65 % menos** que la aplicación completa, frente al 47 % con bsdiff ([Google](https://android-developers.googleblog.com/2016/12/saving-data-reducing-the-size-of-app-updates-by-65-percent.html)).
- **iOS**: el [«{{< lang en >}}App Thinning{{< /lang >}}»](https://help.apple.com/xcode/mac/current/en.lproj/devbbdc5ce4f.html) de Apple solo entrega a cada aparato los recursos de su configuración (resolución de pantalla, arquitectura), en lugar de un binario universal. Los **On-Demand Resources**, que descargaban algunos contenidos solo en el momento en que el usuario los necesitaba, se declararon en vías de abandono en la WWDC 2025, en favor de [Background Assets](https://developer.apple.com/videos/play/wwdc2025/325/), que sigue el mismo principio.

En ambos casos, el principio es el mismo que pide el criterio: cuanto más fina es la división inicial del binario, más puede limitarse una actualización posterior a las entidades realmente modificadas.

{{% /tab %}}

{{% tab tabName="Actualizaciones de software (navegadores, escritorio)" id="Mises à jour logicielles (navigateurs, desktop)" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

Para el software instalado en puestos de trabajo, el caso más documentado es el del **diferencial binario** (binary diffing): un parche que solo contiene los bytes modificados entre dos versiones de un ejecutable, en lugar del binario completo.

[**Courgette**](https://www.chromium.org/developers/design-documents/software-updates-courgette/), el algoritmo que Google desarrolló para las actualizaciones de Chrome, mejora el algoritmo genérico [bsdiff](https://www.daemonology.net/bsdiff/): primero desensambla el código ejecutable para normalizar las direcciones relativas y después calcula el diferencial. En el ejemplo documentado por [el blog de Chromium](https://blog.chromium.org/2009/07/smaller-is-faster-and-safer-too.html), el parche pasó del **6,7 % del tamaño del binario completo con bsdiff solo al 0,76 % con Courgette**, es decir, unas 9 veces menos. El código de Chromium contiene hoy su sucesor, [Zucchini](https://chromium.googlesource.com/chromium/src/+/HEAD/components/zucchini/README.md), diseñado para el mismo uso.

Este mecanismo corresponde directamente a la primera opción citada en la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del criterio: unas «actualizaciones incrementales» en las que «solo se transfieren los datos modificados», por oposición a la separación del binario en módulos independientes (enfoque que ilustran las [«Actualizaciones de aplicaciones (móvil)»](#complement-mises-a-jour-applicatives-mobile)).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) no tienen una ficha dedicada a los mecanismos de actualización, pero la recomendación [**«{{< lang en >}}Modularize bandwidth-heavy components{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#modularize-bandwidth-heavy-components) coincide con el principio de fondo del criterio: «{{< lang en >}}Split large or bandwidth-heavy components into smaller modules that load only when needed. Avoid excessive splitting, as it can increase overhead, reduce caching efficiency, and make code harder to maintain.{{< /lang >}}»

El W3C se refiere a la carga inicial y el criterio 3.6, a las actualizaciones, pero la división sirve para ambas: un código dividido en módulos independientes solo obliga a transferir de nuevo los módulos modificados, como con Android App Bundle o iOS App Thinning ([«Actualizaciones de aplicaciones (móvil)»](#complement-mises-a-jour-applicatives-mobile)). La advertencia contra una división excesiva vale también para las actualizaciones: cada módulo añade una petición y una versión que seguir.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No aplicable»**, sin más justificación. Sin embargo, la casilla «Aplicabilidad» solo excluye los servicios sin actualizaciones. FACE es una aplicación web de página única, escrita con Angular ([criterio 3.1](../3-1_architecture-composants/#plus-loin-retours-dexperience)): en cada despliegue, los navegadores de sus usuarios vuelven a descargar los archivos modificados, que es el caso web de la etapa 1 de la [«Puesta en práctica»](#complement-mise-en-oeuvre). La declaración podía indicar si estos archivos llevan una huella de su contenido, lo que limita la nueva descarga a los archivos modificados.

Otros tres servicios web muestran que la declaración y el funcionamiento real no siempre coinciden. Constataciones del 13 de diciembre de 2026:

- [Les e-novateurs](https://les-enovateurs.com/eco-conception) consideran que el criterio «no se dirige a un servicio web» y lo marcan como «No aplicable». Sin embargo, Next.js nombra sus archivos según su contenido (`/_next/static/css/bde73138bb0390cb.css`) y los sirve con `Cache-Control: public, max-age=31536000, immutable`: un lector solo vuelve a descargar lo que ha cambiado.
- [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) no trata el criterio, aunque sus archivos siguen el mismo principio (`/build/app.69ef393d.css`, guardado en caché un año).
- El [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo valida, ya que, según él, sus actualizaciones son incrementales «como en la mayoría de los sitios web». Sin embargo, sus archivos solo llevan un número de versión (`jquery.min.js?ver=3.7.1`) y llegan sin `Cache-Control` ni `Expires`: el navegador debe adivinar cuánto tiempo conservarlos. Su declaración lo reconoce en el [criterio 6.2](../../frontend/6-2_cache-navigateur/): «La caché del lado del cliente no está implantada.»

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de software, Responsable de calidad

- el [criterio 3.5](../3-5_dissociation-mises-a-jour/) (disociación de las actualizaciones): la **naturaleza** de la actualización, correctiva o evolutiva, mientras que el 3.6 trata del **volumen** transferido;
- el [criterio 6.2](../../frontend/6-2_cache-navigateur/) (caché del navegador): unos archivos guardados en caché y nombrados según su contenido, para que un despliegue solo obligue a volver a descargar los que cambian;
- el [criterio 3.4](../3-4_mises-a-jour-correctives/) (actualizaciones correctivas de los equipos): unos parches proporcionados durante toda la vida útil del equipo, que las actualizaciones incrementales hacen menos pesados.

{{% /tab %}}
{{< /tabs >}}
