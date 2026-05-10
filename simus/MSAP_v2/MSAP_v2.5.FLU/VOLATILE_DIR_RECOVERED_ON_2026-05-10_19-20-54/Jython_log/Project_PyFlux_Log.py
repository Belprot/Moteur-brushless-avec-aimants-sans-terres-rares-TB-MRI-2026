#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\MSAP_v2.4.FLU\persistent\Jython_log\Project_PyFlux_Log_2.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('MSAP_v2.4.FLU')

result = checkPhysic()

Scenario(name='ReferenceValues')

Scenario['ReferenceValues'].adaptive = InactivatedAdaptive()

Scenario['ReferenceValues'].solve(projectName='MSAP_v2.4.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

saveProject()

displayArrows()

displayIsolines()

displayArrows()

displayIsovalues()

VariationParameter['CURRENT'].referenceValue=5.0


Scenario['REFERENCEVALUES'].deleteAllResults()

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.4.FLU')

displayIsovalues()

saveProject()

#! Sat May 09 10:20:10 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.4.FLU')

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsovalues()

VariationParameter['CURRENT'].referenceValue=10.0


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['REFERENCEVALUES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.4.FLU')

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsolines()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsolines()

displayArrows()

displayIsovalues()

displayArrows()

displayIsovalues()

displayIsovalues()

Scenario['REFERENCEVALUES'].deleteAllResults()

meshLines()

meshFaces()

deleteMesh()

MeshPoint['AIR'].value='2.5'


meshLines()

meshFaces()

deleteMesh()

saveProjectAs('MSAP_v2.5.FLU')

buildFaces()

FaceAutomatic[3].delete()
FaceAutomatic[2].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
                      'ALPHA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
                      '-ALPHA_DEG/2'],
                 nature=Nature['STANDARD'])

Point[321].color=Color['Pink']


Point[322].color=Color['Pink']


lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[12],
                            Point[321]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[322],
                            Point[8]],
                  nature=Nature['STANDARD'])

LineSegment[7].delete()
LineSegment[8].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[24],
                      Point[321]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[321],
                      Point[23]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[25],
                      Point[322]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[21],
                      Point[322]],
            nature=Nature['STANDARD'])

buildFaces()

LineSegment[7].delete()
FaceAutomatic[15].delete()
FaceAutomatic[36].delete()
LineSegment[7].delete()
LineSegment[8].delete()
LineSegment[7].delete()
LineSegment[7].delete()
PointCoordinates[23].delete()
LineSegment[7].delete()
LineSegment[7].deleteForce()
saveProject()

LineSegment[383].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[24],
                      Point[321]],
            nature=Nature['STANDARD'])

buildFaces()

FaceAutomatic[2].delete()
Face[18].region=RegionFace['STATIC_AIR']


Face[18].color=Color['Turquoise']


Face[3].region=RegionFace['STATIC_AIR']


result = FaceAutomatic[16,18,3,17].propagate(transformation=Transf['PROPAGATION_STAT'],
          repetitionNumber=11,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[16,97,102,36].region=RegionFace['PH_A_M']


FaceAutomatic[2,17,35,103].region=RegionFace['PH_A_P']


FaceAutomatic[73,107,100,34].region=RegionFace['PH_C_P']


FaceAutomatic[33,101,74,106].region=RegionFace['PH_C_M']


FaceAutomatic[32,98,71,105].region=RegionFace['PH_B_M']


FaceAutomatic[31,99,104,72].region=RegionFace['PH_B_P']


saveProject()

saveProject()

FaceAutomatic[88,76,87,75,86,18,3,85,96,84,95,83,94,82,93,81,92,80,91,79,90,78,89,77].region=RegionFace['STATIC_AIR']


saveProject()

result = checkGeometry()

buildFaces()

deleteMesh()

result = checkGeometry()

LinePropagated[252].delete()
healGeometry()

result = checkGeometry()

healGeometry()

healGeometry()

saveProject()

FaceAutomatic[ALL].delete()
buildFaces()

saveProject()

saveProject()

saveProject()

#! Sat May 09 14:56:07 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.5.FLU')

FaceAutomatic[7,1,10,50,45,40,35,30,25,20,15,12].assignRegion(region=RegionFace['STATOR_IRON'])

FaceAutomatic[69,64,63,65,89,86,83,80,77,74].assignRegion(region=RegionFace['ROTOR_IRON'])

FaceAutomatic[67].assignRegion(region=RegionFace['MAGNET_1'])

FaceAutomatic[93].assignRegion(region=RegionFace['MAGNET_2'])

FaceAutomatic[91].assignRegion(region=RegionFace['MAGNET_3'])

FaceAutomatic[88].assignRegion(region=RegionFace['MAGNET_4'])

FaceAutomatic[85].assignRegion(region=RegionFace['MAGNET_5'])

FaceAutomatic[82].assignRegion(region=RegionFace['MAGNET_6'])

FaceAutomatic[79].assignRegion(region=RegionFace['MAGNET_7'])

FaceAutomatic[76].assignRegion(region=RegionFace['MAGNET_8'])

FaceAutomatic[73].assignRegion(region=RegionFace['MAGNET_9'])

FaceAutomatic[71].assignRegion(region=RegionFace['MAGNET_10'])

saveProject()

FaceAutomatic[11,3,39,41].assignRegion(region=RegionFace['PH_A_P'])

FaceAutomatic[39,41,11,3].assignRegion(region=RegionFace['PH_A_M'])

FaceAutomatic[36,44,13,4].assignRegion(region=RegionFace['PH_A_P'])

FaceAutomatic[21,19,54,46].assignRegion(region=RegionFace['PH_B_M'])

FaceAutomatic[49,51,24,16].assignRegion(region=RegionFace['PH_B_P'])

FaceAutomatic[26,34,58,59].assignRegion(region=RegionFace['PH_C_M'])

FaceAutomatic[31,29,55,62].assignRegion(region=RegionFace['PH_C_P'])

Face[9].region=RegionFace['AIR']


Face[9].color=Color['Turquoise']


FaceAutomatic[17,23,22,28,27,33,32,38,37,43,42,48,47,53,52,57,56,61,60,2,5,6,18,14].region=RegionFace['STATIC_AIR']


FaceAutomatic[72,75,70,66,92,90,87,84,81,78].region=RegionFace['MOBILE_AIR']


Face[8].region=RegionFace['STATIC_AIR']


saveProject()

result = checkGeometry()

checkMesh()

meshFaces()

deleteMesh()

meshFaces()

deleteMesh()

meshFaces()

deleteMesh()

saveProject()

#! Sat May 09 22:13:46 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.5.FLU')

meshDomain()

deleteMesh()

Point[104].mesh=MeshPoint['STATOR_IRON_MEDIUM']


meshDomain()

deleteMesh()

saveProject()

#! Sun May 10 19:09:29 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.5.FLU')

cleanAllMeshInformation()

Point[ALL].assignMeshPoint(meshPoint=MeshPoint['MEDIUM'])

cleanAllMeshInformation()

meshLines()

result = checkGeometry()

saveProject()

Point[ALL].assignMeshPoint(meshPoint=MeshPoint['SMALL'])

saveProject()

#! Sun May 10 19:18:32 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.5.FLU')

