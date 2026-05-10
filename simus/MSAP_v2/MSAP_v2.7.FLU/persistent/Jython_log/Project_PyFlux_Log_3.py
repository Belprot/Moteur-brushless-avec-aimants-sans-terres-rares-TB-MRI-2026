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

#! Sun May 10 19:20:56 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.5.FLU')

cleanAllMeshInformation()

Point[ALL].assignMeshPoint(meshPoint=MeshPoint['MEDIUM'])

meshLines()

meshFaces()

deleteMesh()

Point[62,44,43,32,31,22,1,10,214,196,195,177,176,158,157,139,138,120,119,101,100,82,81,63,64,65,66,79,80,45,46,47,60,61,33,34,35,30,29,23,18,2,4,20,21,215,216,229,230,197,198,199,212,213,178,180,179,193,194,159,160,161,174,175,140,141,142,156,155,121,122,123,102,137,136,103,104,117,118,83,84,85,98,99].mesh=MeshPoint['STATOR_IRON_MEDIUM']


PointInfiniteBox[314,318,313,317,312,316,319,315].mesh=MeshPoint['INFINITE']


saveProject()

meshLines()

meshFaces()

deleteMesh()

Point[257,250,244,241,281,277,273,269,265,261].mesh=MeshPoint['AIR']


meshLines()

meshFaces()

saveProject()

deleteMesh()

meshLines()

PointCoordinates[320].delete()
saveProject()

Point[114,113,112,326,234,89,88,90,111,91,306,95,94,93,92,233,325,97,96,86,87,70,69,67,68,71,72,73,74,75,76,77,78,232,324,53,52,51,50,49,54,55,56,338,58,48,59,323,231,41,40,38,39,37,36,27,28,26,7,6,42,24,321,3,5,11,334,13,14,15,16,8,9,19,17,25,303,302,304,305,105,106,107,108,109,110,307,235,327,133,135,134,132,131,130,126,124,125,127,128,129,236,328,152,151,150,149,308,148,147,146,145,144,143,329,237,168,169,171,170,309,167,166,165,164,163,162,330,238,189,190,188,187,191,192,181,182,351,184,185,310,239,186,331,206,207,208,209,210,211,201,200,202,203,204,311,205,240,332,223,224,225,226,227,228,217,218,219,220,221,222,322,116,115,154,153,173,172].mesh=MeshPoint['AIR_GAP']


Point[291,262,260,259,288,289,258,256,255,286,254,287,251,252,284,253,242,285,245,247,246,248,243,283,300,282,301,280,279,298,278,299,275,276,296,297,274,272,271,294,295,268,270,267,292,293,290,263,264,266].mesh=MeshPoint['MAGNET']


PointCoordinates[249].delete()
saveProject()

meshLines()

deleteMesh()

meshFaces()

deleteMesh()

FaceAutomatic[73,76,79,82,85,88,91,93,67,71].meshGenerator=MeshGenerator['MAPPED']


meshLines()

meshFaces()

saveProject()

saveProject()

checkMesh()

