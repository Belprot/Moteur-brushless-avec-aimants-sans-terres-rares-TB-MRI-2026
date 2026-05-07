#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.3.FLU\persistent\Jython_log\Project_PyFlux_Log_1.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('MSAP_v1.3.FLU')

lastInstance = MeshPoint(name='AIR_GAP',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='1',
          color=Color['Grey'])

lastInstance = MeshPoint(name='MAGNET',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='5',
          color=Color['Grey'])

lastInstance = MeshPoint(name='IRON',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='3',
          color=Color['Grey'])

lastInstance = MeshPoint(name='INFINI',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='10',
          color=Color['Grey'])

MeshPoint['IRON'].value='5'


saveProject()

PointInfiniteBox[199,195,194,198,197,201,200,196].assignMeshPoint(meshPoint=MeshPoint['INFINI'])

Point[7,6,45,44,43,42,41,40,39,38,37,36].assignMeshPoint(meshPoint=MeshPoint['IRON'])

Point[143,160,142,169,141,140,139,138,168,159,177,158,157,167,176,156,166,155,154,175,165,153,152,174,150,173,164,151,149,163,172,148,147,162,146,171,145,161,170,144].assignMeshPoint(meshPoint=MeshPoint['MAGNET'])

Point[47,16,57,46,1,8,9,4,67,56,34,66,55,32,65,54,30,64,53,28,63,52,26,62,51,24,61,50,60,49,59,20,22,48,18,58,187,186,135,137,193,192,191,190,189,188].assignMeshPoint(meshPoint=MeshPoint['AIR_GAP'])

Point[178,134,136,185,184,183,182,181,180,179].assignMeshPoint(meshPoint=MeshPoint['IRON'])

FaceAutomatic[33,32,31,40,39,38,37,36,35,34].assignMeshGenerator(meshGenerator=MeshGenerator['MAPPED'])

meshLines()

Point[ALL].assignMeshPoint(meshPoint=MeshPoint['LARGE'])

meshLines()

Point[ALL].assignMeshPoint(meshPoint=MeshPoint['MEDIUM'])

Point[ALL].assignMeshPoint(meshPoint=MeshPoint['SMALL'])

meshFaces()

saveProject()

#! Tue May 05 15:08:33 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.3.FLU')

deleteMesh()

FaceAutomatic[ALL].assignMeshGenerator(meshGenerator=MeshGenerator['AUTOMATIC'])

meshFaces()

deleteMesh()

cleanAllMeshInformation()

Point[143,160,142,169,138,141,140,139,168,159,177,158,167,157,156,176,155,166,154,175,153,165,152,174,151,164,150,173,149,163,148,172,147,162,146,171,145,161,144,170].assignMeshPoint(meshPoint=MeshPoint['MAGNET'])

PointInfiniteBox[200,196,194,198,199,195,197,201].assignMeshPoint(meshPoint=MeshPoint['INFINI'])

Point[36,17,7,2,6,3,45,35,44,33,43,31,42,29,41,27,40,25,39,23,38,21,37,19,124,113,71,70,47,58,93,92,123,112,14,15,133,122,121,132,131,120,130,119,129,118,128,117,127,116,126,115,125,114,73,72,94,95,59,48,91,57,90,46,68,69,8,13,10,12,11,9,67,111,88,56,66,109,108,87,86,55,65,107,106,85,84,54,64,105,83,82,53,104,63,103,102,81,52,80,62,101,100,78,79,51,99,61,50,76,98,77,97,60,96,75,74,49,110,89].assignMeshPoint(meshPoint=MeshPoint['IRON'])

Point[186,16,1,135,137,4,34,193,32,192,191,190,26,28,30,24,189,22,188,20,187,18].assignMeshPoint(meshPoint=MeshPoint['AIR_GAP'])

saveProject()

MeshPoint['AIR_GAP'].value='0.5'


saveProject()

meshFaces()

deleteMesh()

MeshPoint['MAGNET'].value='2'


MeshPoint['IRON'].value='3'


MeshPoint['INFINI'].value='5'


saveProject()

meshFaces()

deleteMesh()

cleanAllMeshInformation()

PointInfiniteBox[199,195,194,198,196,200,201,197].assignMeshPoint(meshPoint=MeshPoint['INFINI'])

Point[7,41,40,39,38,37,36,6,45,44,43].assignMeshPoint(meshPoint=MeshPoint['IRON'])

MeshPoint['IRON'].value='2'


MeshPoint['INFINI'].value='10'


saveProject()

meshFaces()

deleteMesh()

PointCoordinates[5].assignMeshPoint(meshPoint=MeshPoint['IRON'])

meshFaces()

deleteMesh()

assignMeshGeneratorToFace(face=[Face[32],
                                Face[31],
                                Face[40],
                                Face[39],
                                Face[38],
                                Face[37],
                                Face[36],
                                Face[35],
                                Face[34]],
                          meshGenerator=MeshGenerator['MAPPED'])

assignMeshGeneratorToFace(face=[Face[33]],
                          meshGenerator=MeshGenerator['MAPPED'])

assignMeshGeneratorToFace(face=[Face[5]],
                          meshGenerator=MeshGenerator['AUTOMATIC'])

cleanAllMeshInformation()

deleteMesh()

Point[ALL].assignMeshPoint(meshPoint=MeshPoint['SMALL'])

meshFaces()

deleteMesh()

cleanAllMeshInformation()

PointInfiniteBox[199,195,201,197,198,194,200,196].assignMeshPoint(meshPoint=MeshPoint['INFINI'])

Point[134,136,185,184,183,181,182,180,179,178].assignMeshPoint(meshPoint=MeshPoint['SMALL'])

meshFaces()

cleanAllMeshInformation()

deleteMesh()

PointInfiniteBox[199,195,198,194,201,197,200,196].assignMeshPoint(meshPoint=MeshPoint['INFINI'])

Point[7,6,45,44,43,42,41,40,39,38,37,36,1,4,34,32,30,28,26,24,22,20,18,16].assignMeshPoint(meshPoint=MeshPoint['IRON'])

Point[47,57,46,8,9,67,56,66,55,65,54,64,53,63,52,62,51,61,50,60,49,59,48,58].assignMeshPoint(meshPoint=MeshPoint['AIR_GAP'])

meshFaces()

deleteMesh()

cleanAllMeshInformation()

PointInfiniteBox[199,201,198,200].assignMeshPoint(meshPoint=MeshPoint['INFINI'])

Point[7,6,45,44,43,42,41,40,39,38,37,36].assignMeshPoint(meshPoint=MeshPoint['IRON'])

Point[46,1,8,9,4,67,56,34,66,55,32,65,54,30,64,53,28,63,52,26,62,51,24,61,50,22,60,49,20,59,48,18,58,47,16,57,179,178,134,136,185,184,183,182,181,180].assignMeshPoint(meshPoint=MeshPoint['AIR_GAP'])

meshFaces()

deleteMesh()

cleanAllMeshInformation()

PointInfiniteBox[199,195,194,198,197,201,200,196].assignMeshPoint(meshPoint=MeshPoint['INFINI'])

Point[7,6,45,44,43,42,41,40,39,38,37,36,17,123,112,2,14,3,133,122,35,132,121,33,131,31,130,119,29,129,118,27,128,117,25,127,116,23,126,115,21,125,114,19,113,124,70,71,91,90,68,69,13,10,11,12,15,111,110,89,88,109,108,87,86,107,106,85,84,105,104,83,82,103,102,81,80,101,100,79,78,99,98,77,76,97,96,75,74,95,94,73,72,93,92].assignMeshPoint(meshPoint=MeshPoint['IRON'])

Point[48,18,58,47,16,57,46,1,8,9,4,56,34,66,55,32,65,54,30,64,53,28,63,52,26,62,51,24,61,50,22,60,49,20,59,135,137,67,186,193,192,191,190,189,188,187].assignMeshPoint(meshPoint=MeshPoint['AIR_GAP'])

Point[145,161,144,170,160,143,142,169,138,141,139,140,168,159,177,158,167,157,176,156,166,155,175,154,165,153,174,152,164,151,150,173,163,149,148,172,147,162,146,171].assignMeshPoint(meshPoint=MeshPoint['MAGNET'])

Point[179,178,134,136,185,184,183,181,180].assignMeshPoint(meshPoint=MeshPoint['IRON'])

meshFaces()

deleteMesh()

meshLines()

meshFaces()

deleteMesh()

saveProject()

result = checkGeometry()

cleanAllMeshInformation()

Point[ALL].assignMeshPoint(meshPoint=MeshPoint['AIR_GAP'])

saveProject()

FaceAutomatic[32,31,39,40,38,37,36,35,34,33].assignMeshGenerator(meshGenerator=MeshGenerator['MAPPED'])

meshFaces()

deleteMesh()

PointInfiniteBox[199,195,194,198,201,197,200,196].assignMeshPoint(meshPoint=MeshPoint['INFINI'])

saveProject()

meshFaces()

saveProject()

saveProject()

#! Tue May 05 19:24:02 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.3.FLU')

saveProjectAs('MSAP_v1.31.FLU')

deleteMesh()

ParameterGeom['S1'].expression='50'


ParameterGeom['S2'].expression='20'


ParameterGeom['S3'].expression='10'


ParameterGeom['S6'].expression='10'


ParameterGeom['S6'].expression='5'


ParameterGeom['S4'].expression='10'


ParameterGeom['S4'].expression='15'


ParameterGeom['S5'].expression='10'


ParameterGeom['S5'].expression='5'


ParameterGeom['S5'].expression='3'


ParameterGeom['S1'].expression='40'


ParameterGeom['S2'].expression='10'


ParameterGeom['S1'].expression='30'


ParameterGeom['S2'].expression='20'


ParameterGeom['S3'].expression='5'


ParameterGeom['S4'].expression='10'


ParameterGeom['R1'].expression='40'


ParameterGeom['R1'].expression='20'


ParameterGeom['R2'].expression='5'


ParameterGeom['R1'].expression='15'


ParameterGeom['R2'].expression='10'


ParameterGeom['R2'].expression='12'


ParameterGeom['R2'].expression='10'


ParameterGeom['R3'].expression='10'


ParameterGeom['R4'].expression='3'


saveProject()

saveProject()

meshFaces()

saveProject()

deleteMesh()

saveProject()

Point[36,7,6,45,44,43,42,41,40,39,38,37,19,17,2,3,35,33,31,29,27,25,23,21,188,187,180,179,186,178,135,134,137,193,136,185,192,184,191,183,190,182,189,181].assignMeshPoint(meshPoint=MeshPoint['IRON'])

meshFaces()

deleteMesh()

PointCoordinates[5].assignMeshPoint(meshPoint=MeshPoint['INFINI'])

Point[124,113,123,112,14,15,133,122,132,121,131,120,130,119,129,118,128,117,127,116,126,125,115,114].assignMeshPoint(meshPoint=MeshPoint['IRON'])

meshFaces()

deleteMesh()

MeshPoint['IRON'].value='3'


Point[187,186,135,137,193,192,191,190,189,188].assignMeshPoint(meshPoint=MeshPoint['AIR_GAP'])

Point[145,144,170,161,146,171,147,162,148,172,149,163,150,173,151,164,152,174,153,165,175,154,155,166,176,156,157,167,158,177,159,168,140,139,141,138,142,169,143,160].assignMeshPoint(meshPoint=MeshPoint['MAGNET'])

meshFaces()

MeshPoint['MAGNET'].value='1'


MeshPoint['MAGNET'].value='0.5'


deleteMesh()

meshFaces()

MeshPoint['INFINI'].value='15'


deleteMesh()

meshFaces()

saveProject()

saveProjectAs('1.4.FLU')

lastInstance = ParameterGeom(name='depth',
              expression='200')

lastInstance = ApplicationMagneticDC2D(domain2D=Domain2DPlane(lengthUnit=LengthUnit['MILLIMETER'],
                                               depth='DEPTH'),
                        coilCoefficient=CoilCoefficientAutomatic())

lastInstance = Material(name='IRON_NL',
         propertyBH=PropertyBhNonlinearJmu(initialMur='3600',
                                           js='1.6'))

lastInstance = Material(name='MAGNET_NDFEB',
         propertyBH=PropertyBhMagnetOneDirection(br='1',
                                                 mur='1.1'))

lastInstance = Material(name='COPPER',
         propertyBH=PropertyBhLinear(mur='1'))

lastInstance = VariationParameterPilot(name='CURRENT',
                        referenceValue=0.0)

lastInstance = CoilConductorImposedCurrent(name='I_COIL',
                            rmsModulus='CURRENT')

saveProject()

saveProject()

CoilConductor['I_COIL'].name='I_COIL_1'


lastInstance = CoilConductorImposedCurrent(name='I_COIL_2',
                            rmsModulus='CURRENT')

lastInstance = CoilConductorImposedCurrent(name='I_COIL_3',
                            rmsModulus='CURRENT')

lastInstance = VariationParameterPilot(name='CURRENT_1',
                        referenceValue=0.0)

lastInstance = VariationParameterPilot(name='CURRENT_2',
                        referenceValue=0.0)

lastInstance = VariationParameterPilot(name='CURRENT_3',
                        referenceValue=0.0)

CoilConductor['I_COIL_3'].rmsModulus='CURRENT_3'


CoilConductor['I_COIL_2'].rmsModulus='CURRENT_2'


CoilConductor['I_COIL_1'].rmsModulus='CURRENT_1'


VariationParameterPilot['CURRENT'].delete()
saveProject()

RegionFace['COIL_1'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='20',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['I_COIL_1']))


RegionFace['COIL_2'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='20',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['I_COIL_2']))


RegionFace['COIL_3'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='20',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['I_COIL_3']))


saveProject()

saveProject()

