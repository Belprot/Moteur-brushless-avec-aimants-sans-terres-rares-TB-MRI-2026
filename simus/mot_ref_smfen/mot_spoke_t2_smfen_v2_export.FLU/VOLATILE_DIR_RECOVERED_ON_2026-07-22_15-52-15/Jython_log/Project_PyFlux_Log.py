#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\..\mot_ref_smfen\mot_spoke_t2_smfen_v2.FLU\persistent\Jython_log\Project_PyFlux_Log_30.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('../mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

result = FaceAutomatic[7,64,70,66,65].propagate(transformation=Transf['TRS_ROTOR_2'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[106,7,65,76,114,75,113,74,112,73,111,72,110,71,109,69,108,107,67,68].region=RegionFace['ROTOR_IRON']


lastInstance = Material(name='ALU',
         propertyBH=PropertyBhLinear(mur='1'))

FaceAutomatic[105,66,97,98,99,100,101,102,103,104].region=RegionFace['NON_MAG_MAT']


FaceAutomatic[105,66,97,98,99,100,101,102,103,104].color=Color['Black']


RegionFace['NON_MAG_MAT'].magneticTransient2D=MagneticTransient2DFaceMagnetic(material=Material['ALU'])


RegionFace['NON_MAG_MAT'].color=Color['Green_Dark']


FaceAutomatic[85,115,64,77,78,79,116,80,81,82,83,84].region=RegionFace['MOBILE_AIR']


meshDomain()

deleteMesh()

Face[96].region=RegionFace['MAGNET_2']


Face[96].color=Color['Turquoise']


Face[95].region=RegionFace['MAGNET_3']


Face[92].region=RegionFace['MAGNET_4']


Face[91].region=RegionFace['MAGNET_5']


Face[90].region=RegionFace['MAGNET_6']


Face[89].region=RegionFace['MAGNET_7']


Face[88].region=RegionFace['MAGNET_8']


Face[87].region=RegionFace['MAGNET_9']


Face[86].region=RegionFace['MAGNET_10']


Face[86].color=Color['Turquoise']


Face[96].color=Color['Magenta']


Face[86].color=Color['Magenta']


saveProject()

saveProject()

saveProjectAs('../mot_ref_smfen/mot_spoke_t2_smfen_v2_export.FLU')

