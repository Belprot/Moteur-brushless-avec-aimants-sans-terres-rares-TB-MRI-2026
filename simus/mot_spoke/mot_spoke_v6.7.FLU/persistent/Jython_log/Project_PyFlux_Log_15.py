#! Flux2D 25.0
#! Fri Jul 03 08:59:32 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

deleteMesh()

ParameterGeom['MAG_THIC_A'].expression='5'


ParameterGeom['MAG_THIC_A'].expression='5.5'


ParameterGeom['MAG_THIC_B'].expression='5.5'


ParameterGeom['MAG_LEN'].expression='24'


ParameterGeom['MAG_LEN'].expression='24.5'


ParameterGeom['ROT_TIP_DEP'].expression='1.5'


ParameterGeom['ROT_TIP_GAP'].expression='3'


meshDomain()

deleteMesh()

Face[65].meshGenerator=MeshGenerator['MAPPED']


Face[65].meshGenerator=None


FaceAutomatic[78,77,76,75,65,83,82,81,80,79].assignMeshGenerator(meshGenerator=MeshGenerator['AUTOMATIC'])

meshFaces()

saveProject()

saveProject()

startMacroTransaction()
Scenario['600RPM_5_65A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                    intervals=[IntervalStepNumber(minValue=0.0,
                                                                                  maxValue=0.01,
                                                                                  stepNumber=11)])
Scenario['600RPM_5_65A'].name='600RPM_5_65A : 0.02s pour 600rpm periode complete'
endMacroTransaction()

Scenario['600RPM_5_65A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

displayIsovalues()

displayArrows()

displayIsovalues()

displayArrows()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayArrows()

displayArrows()

saveProject()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-36.0,
                                                                                           maxValue=36.0,
                                                                                           stepValue=3.0)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

Scenario['BALAYAGE_ANGLE_INIT'].deleteAllResults()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=5.65)
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v1.FLU')

saveProject()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

saveProject()

saveProject()

saveProjectAs('mot_spoke_v3.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

deleteMesh()

FaceAutomatic[66,7,74,67,68,69,70,71,72,73].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['ROT_MAG_BEG',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

PointCoordinates[365].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['ROT_MAG_BEG',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

Point[365].uvw=['ROT_MAG_BEG/2',
                '-BETA_DEG/2',
                '0']


Point[365].coordSys=CoordSys['ROTOR']


Point[365].uvw=['ROT_MAG_BEG',
                '-BETA_DEG/2',
                '0']


Point[365].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))',
                '-BETA_DEG/2',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

Line[279,280,419,404,393,382,371,360,349,330].delete()
PointCoordinates[366,365].color=Color['Red_Dark']


PointCoordinates[366,365].color=Color['Pink_Dark']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[244],
                      Point[366]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[241],
                      Point[365]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[366],
                      Point[247]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[365],
                      Point[248]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[365],
                      Point[264]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[366]],
            nature=Nature['STANDARD'])

buildFaces()

FaceAutomatic[7,67].region=RegionFace['ROTOR_IRON']


Face[8].region=RegionFace['MOBILE_AIR']


result = FaceAutomatic[8,7,67].propagate(transformation=Transf['PROPAGATION_ROTOR'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[108,99,109,100,110,101,111,102,112,103,113,114,104,115,105,106,116,107].region=RegionFace['ROTOR_IRON']


FaceAutomatic[68,69,70,71,72,73,74,97,98].region=RegionFace['MOBILE_AIR']


saveProject()

buildFaces()

Line[ALL].setVisible()

result = checkGeometry()

PointCoordinates[365,366].mesh=MeshPoint['MAGNET']


saveProject()

meshFaces()

MeshPoint['AIR'].value='2'


deleteMesh()

meshFaces()

MeshPoint['AIR'].value='1'


deleteMesh()

meshDomain()

MeshPoint['MAGNET'].value='1'


deleteMesh()

meshDomain()

saveProject()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='mot_spoke_v3.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsolines()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=36.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

result = Scenario['BALAYAGE_ANGLE_INIT'].clone(name='BALAYAGE_ANGLE_INIT_PRECIS')

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                                value=600.0))
Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                                     intervals=[IntervalStepValue(minValue=-36.0,
                                                                                                  maxValue=-6.0,
                                                                                                  stepValue=1.0)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].solve(projectName='mot_spoke_v3.FLU')

Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].deleteAllResults()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=1.0E-4,
                                                                                                stepNumber=2)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].solve(projectName='mot_spoke_v3.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=-6.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

