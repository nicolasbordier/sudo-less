---
weight: 550
title: "Data Scientist: herramientas"
linkTitle: "Data Scientist"
description: "Tabla recapitulativa de las herramientas para decidir si hay que entrenar un modelo de IA, medir la energía del entrenamiento y de la inferencia, y reducirla."
icon: "model_training"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Los recursos siguientes sirven para decidir si hay que entrenar un modelo, para medir lo que cuestan el entrenamiento y la inferencia, y para reducir después ese coste (véase la familia [Algoritmia](../../../rgesn/algorithmie/) del RGESN). Completan las herramientas de medición de aplicaciones de la página [Desarrollador backend](../dev-back/) y las herramientas de infraestructura de la página [Arquitecto](../architecte/).

Los criterios del RGESN que corresponden a este perfil, con lo que hay que hacer para cada uno, están en la página [Data Scientist: criterios del RGESN](../../../getting-started/par-metier/data-scientist/).

Las **herramientas prioritarias** son las primeras que conviene poner en marcha: gratuitas, útiles para la mayoría de los proyectos y vinculadas a un criterio «Prioritario» del RGESN o a varios criterios a la vez. Las **herramientas complementarias** responden a una necesidad más específica (un tipo de contenido, un ecosistema o un proveedor concreto), son de pago u ofrecen una alternativa a una herramienta prioritaria.

## Herramientas prioritarias {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Herramientas complementarias {id="outils-complémentaires"}

{{< outils complementaires >}}

---

Dos lógicas se complementan. **Antes de entrenar**, las alternativas sin aprendizaje, el Hub de Hugging Face y compar:IA ayudan a comprobar si basta con un modelo existente, o con ninguno; el AI Energy Score ayuda a elegir el más sobrio, y Green Algorithms estima lo que costará el cálculo. **Durante y después**, CodeCarbon y EcoLogits miden lo que cuestan el entrenamiento y la inferencia, y scikit-learn, LoRA y la cuantización reducen ese coste. Los marcos que regulan estas decisiones, como el RIA del Collectif GreenIT y la AFNOR SPEC 2314 sobre la IA frugal, se presentan en la página [Otros marcos de referencia](../../../autres-referentiels/) (pestaña «IA»).
