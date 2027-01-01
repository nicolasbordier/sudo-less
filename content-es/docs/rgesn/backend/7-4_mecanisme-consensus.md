---
weight: 400
title: "7.4 - Mecanismo de consenso sobrio"
description: "Criterio 7.4 del RGESN: preguntarse primero si hace falta una blockchain, descartar la prueba de trabajo, elegir la prueba de participación o de autoridad, ajustar la frecuencia de los bloques y medir el consumo de los nodos."
icon: "token"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Se apoya el servicio digital en un mecanismo de consenso que minimiza su consumo de recursos?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Backend |
| **Criterio** | 7.4 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio no se basa en un mecanismo de consenso |
| **Perfiles implicados** | Desarrollador, Administrador de sistemas, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.4/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

La huella energética de los servicios digitales basados en una tecnología de blockchain pública dependerá esencialmente del mecanismo de consenso elegido. A diferencia de las blockchains privadas y de consorcio, las blockchains públicas están abiertas a cualquier participante y deben, por tanto, apoyarse en un mecanismo de consenso especialmente seguro. La prueba de trabajo es el mecanismo de consenso utilizado que más energía consume, porque se apoya en la minería. El objetivo es, por tanto, reducir el impacto ambiental de la blockchain evitando cualquier algoritmo de consenso basado en la minería y eligiendo un mecanismo de consenso que consuma menos energía y, en general, menos recursos.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Tener en cuenta los criterios de desempeño ambiental en la elección de la blockchain.

En particular, elegir un mecanismo de consenso alternativo a la prueba de trabajo que no se base en la minería, asegurándose de que el algoritmo de consenso tiene un consumo energético reducido. Por ejemplo:

- Prueba de participación;
- Prueba de participación delegada;
- Prueba de autoridad.

Si es posible, definir los parámetros de la blockchain de manera que se minimice su consumo de energía y de recursos materiales (por ejemplo: la frecuencia de las validaciones o la gestión del tamaño de los bloques).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar el consumo de energía y de recursos materiales del mecanismo de consenso que utiliza el servicio digital: el algoritmo debe haberse probado o estar reconocido como de bajo consumo de energía y de recursos. Según las funcionalidades del servicio, elegir el algoritmo de consenso de la blockchain que permita minimizar el consumo energético necesario. Habrá que asegurarse de que los parámetros de la blockchain minimizan su impacto ambiental.

Si el servicio se basa en una blockchain que recurre a la prueba de trabajo o a un algoritmo de consenso basado en la minería y, de forma general, asociada a un consumo elevado de energía y de recursos, el criterio no se valida.

La elección de la blockchain y la pertinencia del algoritmo de consenso elegido con respecto a los retos ambientales deberán documentarse en la declaración de ecodiseño.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de software, Administrador de sistemas, Desarrollador

**1. Justificar el uso de una blockchain**, comparándola con las alternativas de la pestaña [«¿Hace falta una blockchain?»](#complement-faut-il-une-blockchain). El [criterio 1.1](../../strategie/1-1_evaluation-utilite/) (utilidad del servicio) se aplica también a esta decisión técnica.

**2. En una blockchain pública, descartar la prueba de trabajo** y escribir en ella lo menos posible. Para probar la existencia de documentos, agrupar sus huellas (`SHA-256`) en un árbol de Merkle e inscribir solo su raíz, una vez al día, por ejemplo: una transacción en lugar de una por documento. Ningún dato personal va en la cadena.

**3. En una red privada o de consorcio, elegir la prueba de autoridad.** Besu (antes Hyperledger Besu), un cliente de Ethereum que sirve también para las redes privadas, recomienda QBFT, «{{< lang en >}}the recommended enterprise-grade consensus protocol for private networks{{< /lang >}}». Ya no es compatible con Ethash, su prueba de trabajo ([documentación](https://docs.besu-eth.org/private-networks/how-to/configure/consensus)).

**4. Ajustar la frecuencia de los bloques**, como pide el RGESN. Por defecto, QBFT produce un bloque cada segundo, aunque esté vacío, es decir, 86 400 bloques al día. En el archivo `genesis.json`:

```json
{
  "config": {
    "qbft": {
      "blockperiodseconds": 5,
      "emptyblockperiodseconds": 60,
      "requesttimeoutseconds": 10
    }
  }
}
```

Como máximo un bloque cada cinco segundos cuando hay transacciones, y como máximo un bloque vacío por minuto cuando no las hay, es decir, como máximo 1440 bloques vacíos al día ([documentación de QBFT](https://docs.besu-eth.org/private-networks/how-to/configure/consensus/qbft)). También se ajusta el número de validadores: QBFT necesita cuatro para tolerar un fallo, y cada uno de más añade un servidor.

**5. Medir el consumo de los nodos** que opera el servicio: lectura del proveedor de alojamiento o vatímetro, multiplicada por el número de nodos, en kWh al año, el indicador de MiCA.

**6. Documentar** en la declaración de ecodiseño, como exige el medio de prueba. Por ejemplo: «Red de consorcio Besu, consenso QBFT, cuatro validadores. Como máximo un bloque vacío por minuto. Consumo estimado: 1200 kWh al año. Solo se inscriben las raíces de los árboles de Merkle, una vez al día.»

{{% /tab %}}

{{% tab tabName="¿Hace falta una blockchain?" id="Faut-il une blockchain ?" %}}

Perfiles implicados: Arquitecto de software, Desarrollador

El mecanismo más sobrio sigue siendo no tener ninguno. La CNIL, en [«Blockchain y RGPD: ¿qué soluciones para un uso responsable en presencia de datos personales?»](https://www.cnil.fr/fr/technologies/blockchain-et-rgpd-quelles-solutions-pour-un-usage-responsable-en-presence-de-donnees-personnelles) (en francés, 20 de septiembre de 2018), pide justificar, desde el diseño, el uso «de la tecnología Blockchain en lugar de una tecnología alternativa».

Recuerda también que un dato inscrito en la cadena «no puede modificarse ni suprimirse», y recomienda no almacenar en ella datos personales sin cifrar. Esto choca directamente con los periodos de conservación del [criterio 7.2](../7-2_durees-conservation/): lo que se escribe en una blockchain permanece en ella.

Para las necesidades más habituales, existen otras soluciones:

| Necesidad | Alternativa sin consenso |
|---|---|
| Compartir datos entre unas pocas organizaciones | Una base de datos común, con derechos por organización y un registro de las modificaciones |
| Probar que un documento existía en una fecha | Un sellado de tiempo por parte de una autoridad ([RFC 3161](https://www.rfc-editor.org/rfc/rfc3161)) |
| Probar que un documento no se ha modificado | Una firma electrónica |

{{% /tab %}}

{{% tab tabName="Los mecanismos de consenso" id="Les mécanismes de consensus" %}}

Perfiles implicados: Arquitecto de software

| Mecanismo | Quién valida los bloques | Qué consume | Criterio 7.4 |
|---|---|---|---|
| Prueba de trabajo | El primer minero que resuelve un cálculo | El propio cálculo, cuya dificultad aumenta con la potencia de cálculo de la red | **No validado** |
| Prueba de participación | Un validador elegido por sorteo entre los que han inmovilizado tokens | Los nodos de la red | Compatible |
| Prueba de participación delegada | Delegados elegidos por los poseedores de tokens | Los nodos de los delegados | Compatible |
| Prueba de autoridad | Validadores identificados y autorizados | Los nodos de los validadores | Compatible, para una red privada o de consorcio |

**En la prueba de trabajo, el gasto es el mecanismo de seguridad.** Un atacante tendría que gastar más que todos los demás mineros juntos. Optimizar el software no cambia nada, porque la dificultad se ajusta para mantener el mismo ritmo de bloques.

**Sin minería, el consumo depende del número de nodos y de su hardware.** Es lo que se mide y se ajusta, junto con la frecuencia de los bloques.

{{% /tab %}}

{{% tab tabName="Órdenes de magnitud" id="Ordres de grandeur" %}}

Perfiles implicados: Arquitecto de software, Administrador de sistemas

**Ethereum** pasó de la prueba de trabajo a la prueba de participación el 15 de septiembre de 2022, en la «[Merge](https://ethereum.org/roadmap/merge/)». Según el estudio del Crypto Carbon Ratings Institute (CCRI) que cita [ethereum.org](https://ethereum.org/energy-consumption/), este cambio redujo el consumo eléctrico anual de la red en «{{< lang en >}}more than 99.988%{{< /lang >}}».

La misma página compara consumos anuales, cuyos alcances difieren:

| Red | Consumo anual |
|---|---:|
| Bitcoin (prueba de trabajo) | 149 TWh |
| Ethereum antes de la Merge (prueba de trabajo) | 21 TWh |
| Ethereum después de la Merge (prueba de participación) | 0,0026 TWh, es decir, 2601 MWh |

La misma red, con los mismos usos, consume unas 8000 veces menos sin minería. Esta diferencia muestra el peso del mecanismo de consenso en el impacto de un servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

Ninguna ficha de RWEB, ninguna recomendación del GR491 ni de las Web Sustainability Guidelines del W3C trata de la blockchain. Las pestañas de esta ficha se apoyan, por tanto, en la CNIL (autoridad francesa de protección de datos), el derecho europeo y los propios proyectos.

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="Reglamento MiCA" id="Réglementation MiCA" %}}

Perfiles implicados: Arquitecto de software

El Reglamento europeo relativo a los mercados de criptoactivos (MiCA, Reglamento (UE) 2023/1114) obliga a los proveedores de servicios de criptoactivos a publicar, en su sitio web, las principales incidencias adversas sobre el clima y el medio ambiente del mecanismo de consenso de cada criptoactivo que ofrecen (artículo 66, apartado 5). Los emisores lo hacen en su libro blanco.

El Reglamento Delegado (UE) 2025/422, publicado el 31 de marzo de 2025, fija su contenido ([texto publicado](https://eur-lex.europa.eu/eli/reg_del/2025/422/oj/spa)):

- un indicador obligatorio, el **consumo anual de energía**, en kWh;
- por encima de **500 000 kWh** al año, indicadores adicionales sobre la energía y las emisiones de gases de efecto invernadero.

MiCA solo se refiere a los criptoactivos. Un servicio público que utiliza una blockchain puede, no obstante, retomar estos indicadores para documentar el criterio 7.4 con un método reconocido.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 13 de diciembre de 2026.

| Sitio | Declaración | Justificación |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No aplicable | — |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | No aplicable | «Sin mecanismo de consenso.» |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No aplicable | «El servicio no se basa en un mecanismo de consenso.» |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Sin detallar | — |

**Ninguno de los servicios analizados utiliza una blockchain.** Para un servicio que utilice una, la pestaña [«Órdenes de magnitud»](#complement-ordres-de-grandeur) muestra la diferencia entre dos mecanismos.

**Ethereum** muestra que un cambio de mecanismo es posible, pero costoso: su cadena con prueba de participación, la Beacon Chain, funcionó en paralelo desde el 1 de diciembre de 2020 hasta la Merge del 15 de septiembre de 2022 ([ethereum.org](https://ethereum.org/roadmap/merge/)). En un servicio nuevo, la elección se hace desde el diseño.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de software

- el [criterio 1.1](../../strategie/1-1_evaluation-utilite/) (evaluación de la utilidad): una blockchain debe responder a una necesidad que una base de datos no cubre;
- el [criterio 3.1](../../architecture/3-1_architecture-composants/) (componentes ecodiseñados): su medio de prueba cita la minería entre los componentes tecnológicos que consumen especialmente mucha energía;
- el [criterio 7.2](../7-2_durees-conservation/) (periodos de conservación): un dato inscrito en la cadena no puede suprimirse;
- el [criterio 2.8](../../specifications/2-8_fournisseurs-impacts-environnementaux/) (proveedores): una blockchain que se suministra como servicio corresponde también a la evaluación de los proveedores.

{{% /tab %}}
{{< /tabs >}}
