#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\MSAP_v2.1_D.FLU\persistent\Jython_log\Project_PyFlux_Log_4.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Tue May 12 08:16:50 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.1_D.FLU')

SpatialCurve(name='SpatialCurve_2',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

result = SpectrumAnalysis(curve=Curve2d['SPATIALCURVE_2'],
                 component='B*N',
                 cycle=FullCycle(),
                 numberHarmonics=30,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

Curve2d['SPECTRUM'].visible=0

displayIsolines()

displayIsolines()

Curve2d['SPATIALCURVE_1'].visible=0

result = SpectrumAnalysis(curve=Curve2d['SPATIALCURVE_2'],
                 component='B*N',
                 cycle=FullCycle(),
                 numberHarmonics=100,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['2_NO_VACUUM']])

DeleteAllResults(deletePostprocessingResults='yes')

Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='1.17',
                                                                mur='1.0826')


Scenario(name='REFERENCEVALUES_1')

Scenario['REFERENCEVALUES_1'].adaptive = InactivatedAdaptive()

Scenario['REFERENCEVALUES_1'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.1_D.FLU')

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_STATOR_IRON']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_ROTOR_IRON']])

DeleteAllResults(deletePostprocessingResults='yes')

displayArrowsOnMagnet()

RegionFace['MOBILE_AIR','STATIC_AIR'].color=Color['Blue_Light']


deleteMesh()

ParameterGeom['MANGNET_ANGLE'].expression='20'


ParameterGeom['MANGNET_ANGLE'].expression='23'


ParameterGeom['MANGNET_ANGLE'].expression='25'


saveProjectAs('aaa.FLU')

LinePropagated[396].deleteForce()
PointCoordinates[242,243,303].deleteForce()
Point[302].uvw=['ROTOR_DIA/2+MANGNET_THICK+0.5',
                '0',
                '0']


PointPropagated[315].deleteForce()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2+MANGNET_THICK+0.5',
                      '180'],
                 nature=Nature['STANDARD'])

Point[242].color=Color['Red']


lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[302],
                            Point[242]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[242],
                            Point[302]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[245],
                            Point[264]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[247],
                            Point[296]],
                  nature=Nature['STANDARD'])

buildFaces()

result = FaceAutomatic[64].propagate(transformation=Transf['PROPAGATION_ROTOR'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

assignRegionToFaces(face=[Face[84]],
                    region=RegionFace['ROTOR_IRON'])

assignRegionToFaces(face=[Face[6]],
                    region=RegionFace['STATIC_AIR'])

assignRegionToFaces(face=[Face[64],
                          Face[65],
                          Face[66],
                          Face[67],
                          Face[68],
                          Face[69],
                          Face[70],
                          Face[71],
                          Face[72],
                          Face[82],
                          Face[83]],
                    region=RegionFace['MOBILE_AIR'])

meshDomain()

lastInstance = MeshLineArithmetic(name='entrefer_cercle',
                   color=Color['Grey'],
                   number=90)

LineArcPivotCoord[277,278].mesh=MeshLine['ENTREFER_CERCLE']


meshLines()

meshDomain()

MeshLine['ENTREFER_CERCLE'].number=180


meshDomain()

Scenario(name='REFERENCEVALUES_2')

Scenario['REFERENCEVALUES_2'].adaptive = InactivatedAdaptive()

Scenario['REFERENCEVALUES_2'].solve(projectName='aaa.FLU')

displayIsovalues()

displayIsovalues()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_PH_C_P']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_ROTOR_IRON']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_3',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_STATOR_IRON']])

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['YOKE_THICK'].expression='4'


ParameterGeom['YOKE_THICK'].expression='4.5'


ParameterGeom['TOOTH_THICK'].expression='6'


ParameterGeom['TOOTH_THICK'].expression='7'


ParameterGeom['TOOTH_TIP_LEN'].expression='3'


ParameterGeom['TOOTH_TIP_LEN'].expression='2.5'


ParameterGeom['TOOTH_TIP_LEN'].expression='2.7'


ParameterGeom['TOOTH_TIP_THICK'].expression='12.5'


Scenario(name='REFERENCEVALUES_3')

Scenario['REFERENCEVALUES_3'].adaptive = InactivatedAdaptive()

meshDomain()

Scenario(name='REFERENCEVALUES_4')

Scenario['REFERENCEVALUES_4'].adaptive = InactivatedAdaptive()

Scenario['REFERENCEVALUES_4'].solve(projectName='aaa.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

MeshPoint['STATOR_IRON'].value='2'


meshDomain()

MeshPoint['AIR_GAP'].value='0.5'


lastInstance = MeshPoint(name='air_encoche',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='0.8',
          color=Color['Grey'])

PointCoordinates[24,6].mesh=MeshPoint['AIR_ENCOCHE']


meshDomain()

PointCoordinates[25,7].mesh=MeshPoint['AIR_ENCOCHE']


meshDomain()

MeshPoint['AIR_ENCOCHE'].value='0.7'


meshDomain()

MeshPoint['MAGNET'].value='0.5'


meshDomain()

MeshPoint['MAGNET'].value='0.6'


meshDomain()

saveProject()

lastInstance = MechanicalSetRotation1Axis(name='Rotor',
                           kinematics=RotatingMultiStatic(),
                           rotationAxis=RotationZAxis(coordSys=CoordSys['STATOR'],
                                                      pivot=['0',
                                                             '0']))

lastInstance = MechanicalSetFixed(name='stator')

RegionFace['MAGNET_1','MAGNET_10','MAGNET_2','MAGNET_3','MAGNET_4','MAGNET_5','MAGNET_6','MAGNET_7','MAGNET_8','MAGNET_9','MOBILE_AIR','ROTOR_IRON'].mechanicalSet=MechanicalSet['ROTOR']


Face[92].region=RegionFace['MOBILE_AIR']


RegionFace['STATIC_AIR','STATOR_IRON','PH_A_M','PH_A_P','PH_B_M','PH_B_P','PH_C_M','PH_C_P','INFINITE'].mechanicalSet=MechanicalSet['STATOR']


saveProject()

result = checkGeometry()

checkMesh()

result = checkPhysic()

Scenario(name='rot',
         adaptive=InactivatedAdaptive())

startMacroTransaction()

Scenario['rot'].addPilot(pilot=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                           intervals=[IntervalStepNumber(minValue=-6.0,
                                                                         maxValue=6.0,
                                                                         stepNumber=21)]))

endMacroTransaction()

Scenario['rot'].printConfiguration(mode=-1)

Scenario['ROT'].solve(projectName='aaa.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario(name='optim_1',
         adaptive=InactivatedAdaptive())

startMacroTransaction()

Scenario['optim_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                               intervals=[IntervalStepNumber(minValue=-3.0,
                                                                             maxValue=3.0,
                                                                             stepNumber=11)]))

Scenario['optim_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['MANGNET_ANGLE'],
                                               intervals=[IntervalStepValue(minValue=25.0,
                                                                            maxValue=35.0,
                                                                            stepValue=2.0)]))

endMacroTransaction()

Scenario['optim_1'].printConfiguration(mode=-1)

Scenario['OPTIM_1'].solve(projectName='aaa.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MANGNET_ANGLE'],
                                                                                 limitMin=25.0,
                                                                                 limitMax=35.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['OPTIM_1'],
                  parameterValue=['MANGNET_ANGLE=31.0',
                                  'ANGPOS_ROTOR=3.0'])

selectCurrentStep(activeScenario=Scenario['OPTIM_1'],
                  parameterValue=['MANGNET_ANGLE=33.0',
                                  'ANGPOS_ROTOR=3.0'])

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MANGNET_ANGLE'].expression='32'


meshDomain()

Scenario(name='OPTIM_2',
         adaptive=InactivatedAdaptive())

startMacroTransaction()

Scenario['OPTIM_2'].addPilot(pilot=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                               intervals=[IntervalStepNumber(minValue=-3.0,
                                                                             maxValue=3.0,
                                                                             stepNumber=21)]))

Scenario['OPTIM_2'].addPilot(pilot=MultiValues(parameter=VariationParameter['MANGNET_ANGLE'],
                                               intervals=[IntervalStepValue(minValue=31.0,
                                                                            maxValue=33.0,
                                                                            stepValue=0.2)]))

endMacroTransaction()

Scenario['OPTIM_2'].printConfiguration(mode=-1)

Scenario['OPTIM_2'].solve(projectName='aaa.FLU')

selectCurrentStep(activeScenario=Scenario['OPTIM_2'],
                  parameterValue=['MANGNET_ANGLE=32.0',
                                  'ANGPOS_ROTOR=2.1'])

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

deleteMesh()

ParameterGeom['ROTOR_CORE_LEN'].expression='6'


meshDomain()

Scenario['ROT'].solve(projectName='aaa.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['YOKE_THICK'].expression='4.7'


ParameterGeom['YOKE_THICK'].expression='4.8'


meshDomain()

Scenario(name='REFERENCEVALUES_5')

Scenario['REFERENCEVALUES_5'].adaptive = InactivatedAdaptive()

Scenario['REFERENCEVALUES_5'].solve(projectName='aaa.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

