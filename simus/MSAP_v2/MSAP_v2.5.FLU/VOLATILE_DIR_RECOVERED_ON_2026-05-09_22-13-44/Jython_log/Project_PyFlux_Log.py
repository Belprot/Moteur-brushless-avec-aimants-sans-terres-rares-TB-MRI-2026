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

Point[321,323,324,325,326,328,327,329,330,331,332,322].mesh=MeshPoint['STATOR_IRON']


meshLines()

meshFaces()

deleteMesh()

meshDomain()

deleteMesh()

checkMesh()

meshFaces()

checkMesh()

deleteMesh()

FaceAutomatic[73,71,67,93,91,88,85,82,79,76].assignMeshGenerator(meshGenerator=MeshGenerator['MAPPED'])

Face[24].meshGenerator=MeshGenerator['AUTOMATIC']


meshFaces()

deleteMesh()

Face[24].meshGenerator=None


FaceAutomatic[3,11].delete()
meshFaces()

deleteMesh()

FaceAutomatic[4].delete()
FaceAutomatic[59].delete()
buildFaces()

Face[4].region=RegionFace['PH_A_P']


Face[11].region=RegionFace['PH_A_M']


Face[3].region=RegionFace['PH_A_M']


Face[59].region=RegionFace['PH_C_M']


result = checkGeometry()

meshDomain()

Point[ALL].mesh=MeshPoint['STATOR_IRON']


Point[ALL].mesh=MeshPoint['STATOR_IRON_MEDIUM']


meshDomain()

Point[ALL].mesh=MeshPoint['STATOR_IRON']


deleteMesh()

FaceAutomatic[ALL].delete()
PointPropagated[26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239].delete()
Face[4].usedByWithName()
Face[4].usedByWithName()
Face[4].usedByWithName()
Line[26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276].delete()
