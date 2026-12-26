---
weight: 550
title: "Data Science: Kriterien des RGESN"
linkTitle: "Data Science"
description: "Die Rolle und die konkreten Maßnahmen in der Data Science in einem digitalen Ökodesign-Ansatz."
icon: "model_training"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Data Science entscheidet, ob ein Modell trainiert werden muss, mit welchen Daten, mit welcher Methode und wie oft, und dann, welches Modell den Nutzenden antwortet. Das Training galt lange als der Schritt mit dem höchsten Verbrauch; mit der generativen KI steigt der Anteil der Inferenz, denn jede Anfrage der Nutzenden beansprucht sie, wie [Kriterium 9.7](../../../rgesn/algorithmie/9-7_strategie-inference/) in Erinnerung ruft. Der Themenbereich Algorithmik des RGESN verlangt, diese Entscheidungen mit Messungen zu begründen.

Die Kriterien sind nach den Themenbereichen des RGESN geordnet. Beginnen Sie mit den **vorrangigen** Kriterien: Sie wiegen beim [Fortschrittsgrad](../../../declaration/#onglets-0-calculer-le-score-davancement) am schwersten.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [1.6](../../../rgesn/strategie/1-6_collecte-donnees/): Datenerhebung | Empfohlen | Nur die unbedingt nötigen Daten erheben, auch für das Training eines Modells. |

## 5. Inhalte {id="5-contenus"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/): Archivierung und Löschung veralteter Inhalte | Empfohlen | Veraltete Datensätze und Modelle archivieren oder löschen. |

## 8. Hosting {id="8-hébergement"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [8.6](../../../rgesn/hebergement/8-6_localisation/): Standort des Hostings | Empfohlen | In einem Land mit CO2-armem Strom trainieren und die Inferenz ausführen. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Asynchrone Berechnungen und Übertragungen zum richtigen Zeitpunkt | Empfohlen | Trainings, die warten können, in die Stunden legen, in denen der Strom am CO2-ärmsten ist. |

## 9. Algorithmik {id="9-algorithmie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [9.1](../../../rgesn/algorithmie/9-1_necessite-entrainement/): Notwendigkeit einer Trainingsphase | Vorrangig | Vor dem Training prüfen, dass eine Regel, eine klassische Suche oder ein vorhandenes Modell nicht genügt. |
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/): Sparsamste Lernmethode | Vorrangig | Einen einfachen Bezugspunkt schaffen (Regression, Naive Bayes, Entscheidungsbaum) und die Komplexität nur erhöhen, wenn die Genauigkeit es nachweislich erfordert. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/): Die Trainingsmenge begrenzen | Vorrangig | Von einem vortrainierten Modell ausgehen, die Energie jedes Trainings messen und es beenden, wenn die Qualität nicht mehr steigt. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/): Trainingsdaten auf das Nötige begrenzt | Vorrangig | Vor jeder neuen Erhebung die Lernkurve anhand der verfügbaren Daten zeichnen. |
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/): Häufigkeit des erneuten Trainings der Modelle | Vorrangig | Bedingungen festlegen, die ein erneutes Training auslösen (Qualitätsverlust, Datendrift), statt eines Kalenders. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/): Komprimierung der Modelle | Empfohlen | Die Quantisierung nach dem Training ausprobieren, erst 8, dann 4 Bit, und bei jedem Schritt die Qualität messen. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/): Sparsame Inferenzstrategie | Vorrangig | Das kleinste ausreichende Modell wählen, die Länge der Antworten begrenzen und die Energie jeder Antwort schätzen. |

---

Die Seite [Data Science: Werkzeuge](../../../outils/par-metier/data-scientist/) stellt die konkreten Werkzeuge vor, mit denen sich jeder dieser Punkte messen und prüfen lässt.
