#! Flux2D 25.0
#! Mon Jul 13 15:17:51 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

FaceAutomatic[ALL].setVisible()

saveProject()

saveProjectAs('mot_spoke_v6.5.3_export.FLU')

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/AutomaticPostprocessing.PFM')

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/CreateFluxMotorInnerMagnetWithGeometricParameter.PFM')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

#! Mon Jul 13 15:24:09 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3_export.FLU')

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/CreateFluxMotorInnerMagnet.PFM')

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/SketchMotorSector.PFM')

openSketcher2dContext()

closeSketcher2dContext()

buildFaces()

