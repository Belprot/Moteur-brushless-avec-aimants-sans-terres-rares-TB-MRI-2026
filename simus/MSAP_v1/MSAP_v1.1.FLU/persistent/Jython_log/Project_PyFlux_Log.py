#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_0.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Mon May 04 23:16:34 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.FLU')

ParameterGeom['ALPHA_DEG'].expression='ALPHA*(360/(2*Pi()))'


saveProject()

saveProject()

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[9],
                            Point[8],
                            Point[5]],
                  nature=Nature['STANDARD'])

LineSegment[14].delete()
LineSegment[15].delete()
saveProject()

SymmetryYaxis['SymmetryYaxis_1'].delete()
saveProject()

LineSegment[1].delete()
result = Line[ALL].propagate(transformation=Transf['ROTATION'],
          repetitionNumber=11)

saveProjectAs('MSAP_v1.1.FLU')

lastInstance = InfiniteBoxDisc(DISCOID=['(S1+S2+S3)*2',
                         '(S1+S2+S3)*2+2'])

buildFaces()

saveProject()

