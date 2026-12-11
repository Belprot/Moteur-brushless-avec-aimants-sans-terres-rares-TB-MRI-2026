# Rare-Earth-Free Brushless Permanent-Magnet Motor

**Bachelor's Thesis · Electrical Engineering – Energy Systems · HEIG-VD · 2026**

## Overview

This project investigates alternative permanent-magnet materials and rotor designs to reduce or eliminate the use of rare-earth elements in a brushless motor, while maintaining performance close to an NdFeB reference motor.

The study is also motivated by the **environmental and geopolitical challenges** of rare-earth supply chains. Mining and chemical processing can generate large volumes of waste, contaminate soil and water, and involve radioactive by-products such as thorium and uranium. In parallel, extraction, separation, refining and magnet manufacturing are highly concentrated geographically, particularly in China. This concentration creates strategic dependencies, supply-chain vulnerabilities and exposure to price volatility.

A reference machine and several variants were designed and evaluated using electromagnetic simulations.

## Methodology

- Review of permanent-magnet materials and rare-earth supply-chain challenges.
- Design and simulation of an NdFeB reference motor.
- Comparison of dysprosium-free NdFeB, ferrite and SmFeN magnets.
- Investigation of surface-mounted and flux-concentrating **spoke-type** rotor topologies.
- Evaluation of torque, back-EMF, torque–speed characteristics, efficiency, magnetic saturation, field weakening and demagnetisation risk.

## Key Results

- **Dysprosium-free NdFeB:** a promising way to reduce the use of heavy rare-earth elements while keeping performance close to the reference; neodymium is still required.
- **Ferrite magnets:** enable a fully rare-earth-free design, but their lower magnetic performance reduces torque. A spoke-type rotor improves flux utilisation, although demagnetisation and increased motor dimensions remain important constraints.
- **SmFeN spoke rotor:** achieved **5.35 N·m** at a base speed of **446 rpm**, compared with **6.29 N·m** and **412 rpm** for the NdFeB reference, at the same 40 mm active length. High-current performance is limited by stator saturation. **Note:** SmFeN contains samarium, which is a rare-earth element; this option removes neodymium and dysprosium, but is not fully rare-earth-free.

## Tools

- **Altair Flux2D** – electromagnetic modelling and simulation
- **Altair FluxMotor** – motor design and performance analysis

## Project Information

- **Author:** Meven Ricchieri
- **Supervisor:** Christophe Besson
- **Institution:** Haute École d'Ingénierie et de Gestion du Canton de Vaud (HEIG-VD), HES-SO
- **Date:** 24 July 2026
