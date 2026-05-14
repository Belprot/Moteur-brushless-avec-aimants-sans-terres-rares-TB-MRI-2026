#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.3.FLU')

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

closeProject()

exit()
