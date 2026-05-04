#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.1.FLU')

LineSegment[15].delete()
LineSegment[14].delete()
lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[9],
                            Point[8],
                            Point[5]],
                  nature=Nature['STANDARD'])

saveProject()

saveProjectAs('MSAP_v1.2.FLU')

ParameterGeom['ALPHA_DEG'].expression='ALPHA*((360/2*Pi()))'


saveProject()

result = Line[5,1,7,10,13,9,11,8,6,12,14,4,3].propagate(transformation=Transf['ROTATION'],
          repetitionNumber=11)

ParameterGeom['ALPHA_DEG'].expression='ALPHA*(360/(2*Pi()))'


saveProject()

saveProjectAs('MSAP_v1.3.FLU')

lastInstance = InfiniteBoxDisc(DISCOID=['2*(S1+S2+S3)',
                         '2*(S1+S2+S3)+1'])

SymmetryYaxis['SymmetryYaxis_1'].delete()
saveProject()

searchLineLineIntersection()

searchLineLineIntersection()

searchLineFaceIntersection()

searchPointsSuperimposed()

SearchLineSuperimposed()

searchLinesAbnormal()

searchFacesAbnormal()

searchOpenWires()

closeProject()

exit()
