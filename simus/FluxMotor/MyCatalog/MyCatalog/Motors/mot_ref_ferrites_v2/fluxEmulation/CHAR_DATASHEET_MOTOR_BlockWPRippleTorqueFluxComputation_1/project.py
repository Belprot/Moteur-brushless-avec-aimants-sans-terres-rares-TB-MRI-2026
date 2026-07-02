#! Flux2D 25.0
newProject()
## FluxMotor version
ParameterGeom(name='FLUXMOTOR_VERSION : 2025.0.0', expression='0')
## Geometry
DomainType[1].lengthUnit=LengthUnit['MILLIMETER']
DomainType[1].angleUnit=AngleUnit['DEGREE']
CoordSys['XY1'].parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE'])
## Periodicity
PeriodicityNumberZaxis(physicalType=PeriodicityAnticyclicType(), repetitionNumber='2', domainOriginAngle='0.0')
## Motor structural parameters
ParameterGeom(name='_OS_SN : Number of stator slots', expression='12.0')
ParameterGeom(name='_IM_PN : Number of rotor poles', expression='10.0')
ParameterGeom(name='_IM_ID : Rotor inner diameter', expression='53.0')
ParameterGeom(name='_IM_OD : Rotor outer diameter', expression='71.0')
ParameterGeom(name='_IM_SL : Rotor length', expression='107.0')
ParameterGeom(name='_OS_ID : Stator inner diameter', expression='73.0')
ParameterGeom(name='_OS_OD : Stator outer diameter', expression='125.0')
ParameterGeom(name='_OS_SL : Stator length', expression='107.0')
ParameterGeom(name='_L_EX : Additional lamination extension', expression='0.0')
ParameterGeom(name='_VS : Slot angular shift (Recommended value inferior to a slot pitch)', expression='0.0')
ParameterGeom(name='_AG_L : Airgap length (thickness)', expression='0.999999999999994')
ParameterGeom['_IM_OD'].expression='_OS_ID-2*_AG_L'
ParameterGeom['_IM_SL'].expression='_OS_SL'
## Relative epsilon
startMacroTransaction()
GeomMeshOptions[1].geomRelativeEpsilon=1.0E-5
GeomMeshOptions[1].meshRelativeEpsilon=1.0E-5
endMacroTransaction()
## Motor geometry
## Inner magnet unit parameters
ParameterGeom(name='_IM_ul : ul', expression='1.0')
ParameterGeom(name='_IM_ua : ua', expression='1.0')
ParameterGeom(name='_IM_uv : uv', expression='1.0')
ParameterGeom(name='_IM_u1 : u1', expression='1.0')
## Inner magnet user parameters
ParameterGeom(name='_IM_TM : Magnet thickness', expression='3.0')
ParameterGeom(name='_IM_C : Magnet outer arc (Elec. angle)', expression='162.5')
## Inner magnet internal formulas
ParameterGeom(name='_IM_OR : Outer radius', expression='_IM_OD/2')
ParameterGeom(name='_IM_IR : Inner radius', expression='_IM_ID/2')
ParameterGeom(name='_IM_VE : Half angle of sector', expression='(180*_IM_uv)/_IM_PN')
ParameterGeom(name='_IM_CM : Magnet outer arc (Mech. angle)', expression='(2*_IM_C)/_IM_PN')
ParameterGeom(name='_IM_AM : Magnet area', expression='(_IM_TM*(2*_IM_OR-_IM_TM)*_IM_C*Pi())/(360*_IM_uv)')
ParameterGeom(name='_IM_X1 : x-coordinate of P1', expression='_IM_OR-_IM_TM')
ParameterGeom(name='_IM_Y1 : y-coordinate of P1', expression='0*_IM_ul')
ParameterGeom(name='_IM_X3 : x-coordinate of P3', expression='_IM_OR*Cosd(_IM_CM/2)')
ParameterGeom(name='_IM_Y3 : y-coordinate of P3', expression='_IM_OR*Sind(_IM_CM/2)')
ParameterGeom(name='_IM_X4 : x-coordinate of P4', expression='(_IM_OR-_IM_TM)*Cosd(_IM_CM/2)')
ParameterGeom(name='_IM_Y4 : y-coordinate of P4', expression='(_IM_OR-_IM_TM)*Sind(_IM_CM/2)')
ParameterGeom(name='_IM_X5 : x-coordinate of P5', expression='(_IM_OR-_IM_TM)*Cosd(_IM_VE)')
ParameterGeom(name='_IM_Y5 : y-coordinate of P5', expression='(_IM_OR-_IM_TM)*Sind(_IM_VE)')
ParameterGeom(name='_IM_X6 : x-coordinate of P6', expression='_IM_OR-_IM_TM/2')
ParameterGeom(name='_IM_Y6 : y-coordinate of P6', expression='0*_IM_ul')
ParameterGeom(name='_IM_X7 : x-coordinate of P7', expression='(_IM_OR-_IM_TM/2)*Cosd(_IM_CM/2)')
ParameterGeom(name='_IM_Y7 : y-coordinate of P7', expression='(_IM_OR-_IM_TM/2)*Sind(_IM_CM/2)')
## Inner magnet geometry
CoordSysCartesian(name='_IM_CART : Inner magnet - Reference cartesian coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='_VS'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_IM_POLAR : Inner magnet - Reference polar coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='_VS'),
                    visibility=Visibility['VISIBLE'])
CoordSysCartesian(name='_IM_sym_cart : Inner magnet - Symmetric cartesian coordinate system', parentCoordSys=Local(coordSys=CoordSys['_IM_CART']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='180.0/_IM_PN'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_IM_sym_polar : Inner magnet - Symmetric polar coordinate system', parentCoordSys=Local(coordSys=CoordSys['_IM_POLAR']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='180.0/_IM_PN'),
                    visibility=Visibility['VISIBLE'])
ParameterGeom(name='_IM_CS1_Rot1 : _IM_CS1_Rot1', expression='(-90)*_IM_uv')
ParameterGeom(name='_IM_CS1_Rot2 : _IM_CS1_Rot2', expression='0*_IM_uv')
CoordSysCartesian(name='_IM_CS1 : Inner magnet - Polarization coordinate system', parentCoordSys=Local(coordSys=CoordSys['_IM_sym_polar']), 
                  origin=['_IM_OR-_IM_TM/2', '0*_IM_uv'], rotationAngles=RotationAngles(angleZ='_IM_CS1_Rot1-_IM_CS1_Rot2'),
                  visibility=Visibility['VISIBLE'])
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_polar'],
                 uvw=['_IM_OR', '0*_IM_uv'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['_IM_X3', '_IM_Y3'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['_IM_X4', '_IM_Y4'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['_IM_X1', '_IM_Y1'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['_IM_X5', '_IM_Y5'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0*_IM_ul', '0*_IM_uv'],
                  defPoint=[Point[1], Point[2]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[3], Point[2]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0*_IM_ul', '0*_IM_uv'],
                  defPoint=[Point[4], Point[3]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0*_IM_ul', '0*_IM_uv'],
                  defPoint=[Point[3], Point[5]], nature=Nature['STANDARD'])
## Outer slot unit parameters
ParameterGeom(name='_OS_ul : ul', expression='1.0')
ParameterGeom(name='_OS_ua : ua', expression='1.0')
ParameterGeom(name='_OS_uv : uv', expression='1.0')
ParameterGeom(name='_OS_u1 : u1', expression='1.0')
## Outer slot user parameters
ParameterGeom(name='_OS_HS : Slot height', expression='21.2')
ParameterGeom(name='_OS_WT : Tooth width', expression='8.0')
ParameterGeom(name='_OS_HO : Height of slot opening', expression='3.2')
ParameterGeom(name='_OS_WO : Width of slot opening', expression='7.0')
ParameterGeom(name='_OS_R : Slot bottom radius', expression='57.7')
ParameterGeom(name='_OS_V : Undercut angle of stator tooth tip', expression='0.0')
## Outer slot internal formulas
ParameterGeom(name='_OS_OR : Outer radius', expression='_OS_OD/2')
ParameterGeom(name='_OS_IR : Inner radius', expression='_OS_ID/2')
ParameterGeom(name='_OS_VE : Half angle of sector', expression='(180*_OS_uv)/_OS_SN')
ParameterGeom(name='_OS_X1 : y-coordinate of P1', expression='_OS_IR*Cosd(Asind(_OS_WO/2/_OS_IR))')
ParameterGeom(name='_OS_Y1 : x-coordinate of P1', expression='_OS_WO/2')
ParameterGeom(name='_OS_X2 : y-coordinate of P2', expression='_OS_X1+_OS_HO')
ParameterGeom(name='_OS_Y2 : x-coordinate of P2', expression='_OS_WO/2')
ParameterGeom(name='_OS_X3a : y-coordinate of P3 (intermediary parameter)', expression='Sqrt(_OS_X2**2+_OS_Y2**2)*Cosd(_OS_VE-Atan2d(_OS_Y2,_OS_X2))')
ParameterGeom(name='_OS_Y3a : x-coordinate of P3 (intermediary parameter)', expression='Sqrt(_OS_X2**2+_OS_Y2**2)*Sind(_OS_VE-Atan2d(_OS_Y2,_OS_X2))')
ParameterGeom(name='_OS_X3b : y-coordinate of P3 (intermediary parameter)', expression='(_OS_WT/2-_OS_Y3a)/(-Tand(90*_OS_uv-_OS_VE-_OS_V))+_OS_X3a')
ParameterGeom(name='_OS_X3 : y-coordinate of P3', expression='Sqrt(_OS_X3b**2+(_OS_WT/2)**2)*Cosd(_OS_VE-Atan2d(_OS_WT/2,_OS_X3b))')
ParameterGeom(name='_OS_Y3 : x-coordinate of P3', expression='Sqrt(_OS_X3b**2+(_OS_WT/2)**2)*Sind(_OS_VE-Atan2d(_OS_WT/2,_OS_X3b))')
ParameterGeom(name='_OS_X5 : y-coordinate of P5', expression='_OS_X1+_OS_HS')
ParameterGeom(name='_OS_Y5 : x-coordinate of P5', expression='0*_OS_ul')
ParameterGeom(name='_OS_X4C5 : y-coordinate of P4C5', expression='_OS_X1+_OS_HS-_OS_R')
ParameterGeom(name='_OS_Y4C5 : x-coordinate of P4C5', expression='0*_OS_ul')
ParameterGeom(name='_OS_K1 : Second order equation 1st coefficient (X4)', expression='1+Tand(_OS_VE)**2')
ParameterGeom(name='_OS_K2 : Second order equation 2nd coefficient (X4)', expression='(-2)*(_OS_X4C5+(Tand(_OS_VE)*_OS_WT)/2/Cosd(_OS_VE))')
ParameterGeom(name='_OS_K3 : Second order equation 3rd coefficient (X4)', expression='_OS_X4C5**2-_OS_R**2+(_OS_WT/2/Cosd(_OS_VE))**2')
ParameterGeom(name='_OS_X4 : y-coordinate of P4', expression='(-_OS_K2+Sqrt(_OS_K2**2-4*_OS_K1*_OS_K3))/2/_OS_K1')
ParameterGeom(name='_OS_Y4 : x-coordinate of P4', expression='Tand(_OS_VE)*_OS_X4-_OS_WT/2/Cosd(_OS_VE)')
ParameterGeom(name='_OS_X6 : y-coordinate of P6', expression='Sqrt(_OS_X4**2+_OS_Y4**2)*Cosd(_OS_VE)')
ParameterGeom(name='_OS_Y6 : x-coordinate of P6', expression='Sqrt(_OS_X4**2+_OS_Y4**2)*Sind(_OS_VE)')
ParameterGeom(name='_OS_X7 : y-coordinate of P7', expression='Sqrt(_OS_X3**2+_OS_Y3**2)*Cosd(_OS_VE)')
ParameterGeom(name='_OS_Y7 : x-coordinate of P7', expression='Sqrt(_OS_X3**2+_OS_Y3**2)*Sind(_OS_VE)')
ParameterGeom(name='_OS_ASa : Elementary area (trapezes)', expression='(_OS_WO/2+_OS_Y3)*(_OS_X3-_OS_X2)+(_OS_Y3+_OS_Y4)*(_OS_X4-_OS_X3)')
ParameterGeom(name='_OS_V1 : Angle between 5 et 4 centered on PT4C5', expression='Acosd((_OS_X4-(_OS_X5-_OS_R))/_OS_R)')
ParameterGeom(name='_OS_ASb : Elementary area (arc)', expression='((_OS_R**2*_OS_V1)/_OS_uv*Pi())/180-(_OS_R**2*Sind(2*_OS_V1))/2')
ParameterGeom(name='_OS_AS : Slot area', expression='_OS_ASa+_OS_ASb')
ParameterGeom(name='_OS_K : Coefficient for computing WC & HTC', expression='Sqrt((2*_OS_Y3)**2-4*Tand(_OS_VE)*((_OS_Y3+_OS_Y2)*(_OS_X3-_OS_X2)-_OS_AS/2))')
ParameterGeom(name='_OS_HTC : Height of the upper layer', expression='((-2)*_OS_Y3+_OS_K)/2/Tand(_OS_VE)')
ParameterGeom(name='_OS_WC : Width of one layer (Mean value)', expression='2*(_OS_Y3+_OS_HTC*Tand(_OS_VE))')
ParameterGeom(name='_OS_XI1 : y-coordinate of Pi1', expression='_OS_X2')
ParameterGeom(name='_OS_YI1 : x-coordinate of Pi1', expression='0*_OS_ul')
ParameterGeom(name='_OS_XI2 : y-coordinate of Pi2', expression='_OS_X3+_OS_HTC')
ParameterGeom(name='_OS_YI2 : x-coordinate of Pi2', expression='_OS_WC/2')
ParameterGeom(name='_OS_XI3 : y-coordinate of Pi3', expression='_OS_X3+_OS_HTC')
ParameterGeom(name='_OS_YI3 : x-coordinate of Pi3', expression='0*_OS_ul')
## Outer slot geometry
CoordSysCartesian(name='_OS_CART : Outer slot - Reference cartesian coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='_VS'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_OS_POLAR : Outer slot - Reference polar coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='_VS'),
                    visibility=Visibility['VISIBLE'])
CoordSysCartesian(name='_OS_sym_cart : Outer slot - Symmetric cartesian coordinate system', parentCoordSys=Local(coordSys=CoordSys['_OS_CART']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='180.0/_OS_SN'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_OS_sym_polar : Outer slot - Symmetric polar coordinate system', parentCoordSys=Local(coordSys=CoordSys['_OS_POLAR']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='180.0/_OS_SN'),
                    visibility=Visibility['VISIBLE'])
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X4', '_OS_Y4'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X6', '_OS_Y6'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X5', '_OS_Y5'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_XI2', '_OS_YI2'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X3', '_OS_Y3'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X7', '_OS_Y7'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X1', '_OS_Y1'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X2', '_OS_Y2'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_polar'],
                 uvw=['_OS_IR', '_OS_VE'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_XI3', '_OS_YI3'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_XI1', '_OS_YI1'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_sym_polar'], pivotCoord=['0*_OS_ul', '0*_OS_uv'],
                  defPoint=[Point[6], Point[7]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_sym_cart'], pivotCoord=['_OS_X4C5', '_OS_Y4C5'],
                  defPoint=[Point[8], Point[6]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[9], Point[6]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[10], Point[9]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_sym_polar'], pivotCoord=['0*_OS_ul', '0*_OS_uv'],
                  defPoint=[Point[10], Point[11]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[12], Point[13]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_sym_polar'], pivotCoord=['0*_OS_ul', '0*_OS_uv'],
                  defPoint=[Point[12], Point[14]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[13], Point[10]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[9], Point[15]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[15], Point[16]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[16], Point[13]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[8], Point[15]], nature=Nature['STANDARD'])
## Shaft unit parameters
ParameterGeom(name='_S_ul : ul', expression='1.0')
ParameterGeom(name='_S_ua : ua', expression='1.0')
ParameterGeom(name='_S_uv : uv', expression='1.0')
ParameterGeom(name='_S_u1 : u1', expression='1.0')
## Shaft user parameters
## Shaft internal formulas
ParameterGeom(name='_S_V : V', expression='(_S_uv*360)/_IM_PN')
ParameterGeom(name='_S_X1 : X1', expression='0')
ParameterGeom(name='_S_Y1 : Y1', expression='0')
ParameterGeom(name='_S_X2 : X2', expression='_IM_ID/2')
ParameterGeom(name='_S_X3 : X3', expression='_S_X2*Cosd(_S_V)')
ParameterGeom(name='_S_Y3 : Y3', expression='_S_X2*Sind(_S_V)')
## Shaft geometry
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_CART'],
                 uvw=['_S_X2', '_S_Y1'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_CART'],
                 uvw=['_S_X3', '_S_Y3'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['XY1'],
                 uvw=['0.0', '0.0'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_CART'], pivotCoord=['_S_X1', '_S_Y1'],
                  defPoint=[Point[17], Point[18]], nature=Nature['STANDARD'])
## Lamination unit parameters
ParameterGeom(name='_L_ul : ul', expression='1.0')
ParameterGeom(name='_L_ua : ua', expression='1.0')
ParameterGeom(name='_L_uv : uv', expression='1.0')
ParameterGeom(name='_L_u1 : u1', expression='1.0')
## Lamination user parameters
## Lamination internal formulas
ParameterGeom(name='_L_V : V', expression='(_L_uv*360)/_OS_SN')
ParameterGeom(name='_L_X1 : X1', expression='0')
ParameterGeom(name='_L_Y1 : Y1', expression='0')
ParameterGeom(name='_L_X2 : X2', expression='_OS_OD/2')
ParameterGeom(name='_L_Y2 : Y2', expression='0')
ParameterGeom(name='_L_X3 : X3', expression='_OS_OD/2+_L_EX')
ParameterGeom(name='_L_X4 : X4', expression='_L_X3*Cosd(_L_V)')
ParameterGeom(name='_L_Y4 : Y4', expression='_L_X3*Sind(_L_V)')
ParameterGeom(name='_L_X5 : X5', expression='_L_X2*Cosd(_L_V)')
ParameterGeom(name='_L_Y5 : Y5', expression='_L_X2*Sind(_L_V)')
## Lamination geometry
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_CART'],
                 uvw=['_L_X3', '_L_Y2'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_CART'],
                 uvw=['_L_X4', '_L_Y4'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_CART'], pivotCoord=['_L_X1', '_L_Y1'],
                  defPoint=[Point[20], Point[21]], nature=Nature['STANDARD'])
## Airgap unit parameters
ParameterGeom(name='_AG_ul : ul', expression='1.0')
ParameterGeom(name='_AG_ua : ua', expression='1.0')
ParameterGeom(name='_AG_uv : uv', expression='1.0')
ParameterGeom(name='_AG_u1 : u1', expression='1.0')
## Airgap user parameters
## Airgap internal formulas
ParameterGeom(name='_AG_V : V', expression='(_AG_uv*360)/_IM_PN')
ParameterGeom(name='_AG_X0 : X0', expression='0')
ParameterGeom(name='_AG_Y0 : Y0', expression='0')
ParameterGeom(name='_AG_X1 : X1', expression='_IM_OD/2')
ParameterGeom(name='_AG_Y1 : Y1', expression='0')
ParameterGeom(name='_AG_X2 : X2', expression='_IM_OD/2*Cosd(_AG_V)')
ParameterGeom(name='_AG_Y2 : Y2', expression='_IM_OD/2*Sind(_AG_V)')
ParameterGeom(name='_AG_X4 : X4', expression='_OS_ID/2*Cosd(_AG_V)')
ParameterGeom(name='_AG_Y4 : Y4', expression='_OS_ID/2*Sind(_AG_V)')
ParameterGeom(name='_AG_X3 : X3', expression='_OS_ID/2')
ParameterGeom(name='_AG_Y3 : Y3', expression='0')
ParameterGeom(name='_AG_X5 : X5', expression='(_IM_OD+_OS_ID)/4')
ParameterGeom(name='_AG_Y5 : Y5', expression='0')
ParameterGeom(name='_AG_X6 : X6', expression='(_IM_OD+_OS_ID)/4*Cosd(_AG_V)')
ParameterGeom(name='_AG_Y6 : Y6', expression='(_IM_OD+_OS_ID)/4*Sind(_AG_V)')
## Airgap geometry
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_CART'],
                 uvw=['_AG_X5', '_AG_Y5'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_CART'],
                 uvw=['_AG_X6', '_AG_Y6'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_CART'], pivotCoord=['_AG_X0', '_AG_Y0'],
                  defPoint=[Point[22], Point[23]], nature=Nature['STANDARD'])
## Inner magnet transformations
TransfSymmetryLine2PT(name='_IM_magnetSym : Inner magnet - Symetry', coordSys=CoordSys['_IM_sym_polar'],
                      firstPoint=['0.0', '0.0' , '0'], secondPoint=['100.0', '0.0' , '0'])
sym=Line[1,2,3,4].propagate(transformation=Transf['_IM_magnetSym'], repetitionNumber=1)
symLines=sym.get('lines')
lines=symLines.union(Line[1,2,3,4])
TransfRotation3AnglesPivotCoord(name='_IM_magnetRot : Inner magnet - Propagation', coordSys=CoordSys['_IM_POLAR'],
                                pivotCoord=['0.0', '0.0' , '0'], rotationAngles=RotationAngles(angleZ='36.0'))
lines.propagate(transformation=Transf['_IM_magnetRot'], repetitionNumber=4)
## Outer slot transformations
TransfSymmetryLine2PT(name='_OS_Slot_sym : Outer slot - Symmetry', coordSys=CoordSys['_OS_sym_polar'],
                      firstPoint=['0.0', '0.0' , '0'], secondPoint=['100.0', '0.0' , '0'])
sym=Line[5,6,7,8,9,10,11,12,13,14,15,16].propagate(transformation=Transf['_OS_Slot_sym'], repetitionNumber=1)
symLines=sym.get('lines')
lines=symLines.union(Line[5,6,7,8,9,10,11,12,13,14,15,16])
TransfRotation3AnglesPivotCoord(name='_OS_slotRot : Outer slot - Propagation', coordSys=CoordSys['_OS_POLAR'],
                                pivotCoord=['0.0', '0.0' , '0'], rotationAngles=RotationAngles(angleZ='29.999999999999996'))
lines.propagate(transformation=Transf['_OS_slotRot'], repetitionNumber=5)
## Shaft transformations
TransfRotation3AnglesPivotCoord(name='_S_shaftRot : Shaft - Propagation', coordSys=CoordSys['_IM_POLAR'],
                                pivotCoord=['0.0', '0.0' , '0'], rotationAngles=RotationAngles(angleZ='36.0'))
Line[17].propagate(transformation=Transf['_S_shaftRot'], repetitionNumber=4)
## Lamination transformations
TransfRotation3AnglesPivotCoord(name='_L_laminationRot : Lamination - Propagation', coordSys=CoordSys['_OS_POLAR'],
                                pivotCoord=['0.0', '0.0' , '0'], rotationAngles=RotationAngles(angleZ='29.999999999999996'))
Line[18].propagate(transformation=Transf['_L_laminationRot'], repetitionNumber=5)
## Airgap transformations
TransfRotation3AnglesPivotCoord(name='_AG_airgapRot : Airgap - Propagation', coordSys=CoordSys['_OS_POLAR'],
                                pivotCoord=['0.0', '0.0' , '0'], rotationAngles=RotationAngles(angleZ='36.0'))
Line[19].propagate(transformation=Transf['_AG_airgapRot'], repetitionNumber=4)
## Infinite box
InfiniteBoxDisc(DISCOID=['(_OS_OD+2*_L_EX)*0.75', '(_OS_OD+2*_L_EX)*1.05'])
InfiniteBoxDisc['InfiniteBoxDisc'].complete2D(buildingOption='FACES', coordSys=CoordSys['XY1'], linkMesh='LinkMesh')
## Application
ApplicationMagneticDC2D(domain2D=Domain2DPlane(lengthUnit=LengthUnit['MILLIMETER'], depth='_OS_SL'),
                        coilCoefficient=CoilCoefficientAutomatic())
## Physic
## Mechanical sets
MechanicalSetFixed(name='STATOR : Stator Mechanical Set')
MechanicalSetRotation1Axis(name='ROTOR : Rotor Mechanical Set', kinematics=RotatingMultiStatic(),
                           rotationAxis=RotationZAxis(coordSys=CoordSys['XY1'],
                           pivot=['0', '0']))
## Circuit
CurrentStrandedCoil(name='PHASE_1_PP_1 : Phase 1 pp 1 - Coil conductor', rmsModulus='0')
CurrentStrandedCoil(name='PHASE_2_PP_1 : Phase 2 pp 1 - Coil conductor', rmsModulus='0')
CurrentStrandedCoil(name='PHASE_3_PP_1 : Phase 3 pp 1 - Coil conductor', rmsModulus='0')
## Winding turn parameter
VariationParameterPilot(name='TURNS : Number of turns per coil', referenceValue=56.0)
## Colors
Color(name='CONDUCTOR', code=[255, 0, 0])
Color(name='FLUID', code=[190, 240, 255])
Color(name='SHAFT', code=[168, 168, 168])
Color(name='SHAFT_RING', code=[70, 70, 70])
Color(name='YOKE', code=[100, 100, 100])
Color(name='NORTH_MAGNET', code=[255, 100, 1])
Color(name='SOUTH_MAGNET', code=[255, 200, 69])
Color(name='BAR', code=[255, 200, 69])
Color(name='INSULATOR', code=[255, 255, 190])
Color(name='PHASE_1_POS', code=[255, 0, 0])
Color(name='PHASE_1_NEG', code=[140, 0, 0])
Color(name='PHASE_2_POS', code=[0, 255, 0])
Color(name='PHASE_2_NEG', code=[0, 140, 0])
Color(name='PHASE_3_POS', code=[0, 0, 255])
Color(name='PHASE_3_NEG', code=[0, 0, 140])
Color(name='QUOTE', code=[16, 16, 16])
Color(name='MECHANICAL_DEVICE', code=[44, 44, 44])
Color(name='FERROMAGNETIC_WEDGE', code=[70, 70, 70])
Color(name='HUB', code=[44, 44, 44])
## Materials
Material(name='_U_FB6N',
         propertyBH=PropertyBhMagnetOneDirection(br='0.44', mur='1.354'),
         propertyJE=PropertyJeTLinearFunction(slope='0.0', rhoConstant='1.6E-6', 
                          referenceTemperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE']),
                          temperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE'])))
Material(name='_U_ST52_IRON',
         propertyBH=PropertyBhNonlinearJmuknee(initialMur='1500.0', js='1.65', knee='0.8'),
         propertyJE=PropertyJeTLinearFunction(slope='0.001', rhoConstant='7.2E-7', 
                          referenceTemperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE']),
                          temperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE'])),
         propertyLosses=PropertyLossesModifiedBertotti(k1Coefficient=0.0,
                               k2Coefficient=0.0,
                               k3Coefficient=0.0,
                               a1Exponent=0.0,
                               a2Exponent=0.0,
                               a3Exponent=0.0))
Material(name='_U_M400_50A',
         propertyBH=PropertyBhNonlinearJmuknee(initialMur='16460.0', js='2.03', knee='4.018'),
         propertyJE=None,
         propertyLosses=PropertyLossesModifiedBertotti(k1Coefficient=181.0,
                               k2Coefficient=1.44,
                               k3Coefficient=1.0E-8,
                               a1Exponent=2.0,
                               a2Exponent=2.0,
                               a3Exponent=1.5))
Material(name='_B_Copper',
         propertyBH=PropertyBhLinear(mur='1.0'),
         propertyJE=PropertyJeTLinearFunction(slope='0.00393', rhoConstant='1.724E-8', 
                          referenceTemperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE']),
                          temperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE'])))
# Fluid _B_Air is set to air.
## Regions
airFaces=Face[ALL]
## Shaft regions
SHAFT_Faces=PyOcList(session,Face)
## Shaft location regions
RegionFace(name='_S_FluidRegion : Shaft location : Shaft location', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['_S_FluidRegion'].mechanicalSet=MechanicalSet['ROTOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[12.601498840910784,4.094475175468053], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
regionFaces.assignRegion(region=RegionFace['_S_FluidRegion'])
SHAFT_Faces=SHAFT_Faces.union(regionFaces)
airFaces=airFaces.complement(SHAFT_Faces)
## Magnet regions
magnetFaces=PyOcList(session,Face)
## _IM_MAGNET_1 regions
RegionFace(name='_IM_MAGNET_1 : _IM_MAGNET_1 : _IM_MAGNET_1', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_FB6N']), 
           color=Color['NORTH_MAGNET'], visibility=Visibility['VISIBLE'])
orientRegSurfMaterial(region=RegionFace['_IM_MAGNET_1'], 
                      coordSys=CoordSys['_IM_CART'], orientation='Direction', angle='16.25')
RegionFace['_IM_MAGNET_1'].mechanicalSet=MechanicalSet['ROTOR']
magnetRegionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[30.52640804057876,14.971252858063961], coordSys=CoordSys['XY1'])
magnetRegionFaces=magnetRegionFaces.union(face)
magnetRegionFaces.assignRegion(region=RegionFace['_IM_MAGNET_1'])
magnetFaces=magnetFaces.union(magnetRegionFaces)
CoordSysPropagated(name='_IM_CART_1 : Inner magnet - Reference cartesian coordinate system',
                  visibility=Visibility['VISIBLE'],
                  transf=Transf['_IM_magnetRot'],
                  coordSys=CoordSys['_IM_CART'])
## _IM_MAGNET_2 regions
RegionFace(name='_IM_MAGNET_2 : _IM_MAGNET_2 : _IM_MAGNET_2', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_FB6N']), 
           color=Color['SOUTH_MAGNET'], visibility=Visibility['VISIBLE'])
orientRegSurfMaterial(region=RegionFace['_IM_MAGNET_2'], 
                      coordSys=CoordSys['_IM_CART_1'], orientation='Direction', angle='196.25')
RegionFace['_IM_MAGNET_2'].mechanicalSet=MechanicalSet['ROTOR']
propFaces=PyOcList(session,Face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[15.896501243740724,30.054970440972816], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
propFaces.assignRegion(region=RegionFace['_IM_MAGNET_2'])
magnetFaces=magnetFaces.union(propFaces)
CoordSysPropagated(name='_IM_CART_2 : Inner magnet - Reference cartesian coordinate system',
                  visibility=Visibility['VISIBLE'],
                  transf=Transf['_IM_magnetRot'],
                  coordSys=CoordSys['_IM_CART_1'])
## _IM_MAGNET_3 regions
RegionFace(name='_IM_MAGNET_3 : _IM_MAGNET_3 : _IM_MAGNET_3', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_FB6N']), 
           color=Color['NORTH_MAGNET'], visibility=Visibility['VISIBLE'])
orientRegSurfMaterial(region=RegionFace['_IM_MAGNET_3'], 
                      coordSys=CoordSys['_IM_CART_2'], orientation='Direction', angle='16.25')
RegionFace['_IM_MAGNET_3'].mechanicalSet=MechanicalSet['ROTOR']
propFaces=PyOcList(session,Face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-4.805328726001294,33.65871084630347], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
propFaces.assignRegion(region=RegionFace['_IM_MAGNET_3'])
magnetFaces=magnetFaces.union(propFaces)
CoordSysPropagated(name='_IM_CART_3 : Inner magnet - Reference cartesian coordinate system',
                  visibility=Visibility['VISIBLE'],
                  transf=Transf['_IM_magnetRot'],
                  coordSys=CoordSys['_IM_CART_2'])
## _IM_MAGNET_4 regions
RegionFace(name='_IM_MAGNET_4 : _IM_MAGNET_4 : _IM_MAGNET_4', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_FB6N']), 
           color=Color['SOUTH_MAGNET'], visibility=Visibility['VISIBLE'])
orientRegSurfMaterial(region=RegionFace['_IM_MAGNET_4'], 
                      coordSys=CoordSys['_IM_CART_3'], orientation='Direction', angle='196.25')
RegionFace['_IM_MAGNET_4'].mechanicalSet=MechanicalSet['ROTOR']
propFaces=PyOcList(session,Face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-23.671686449527048,24.40596772585094], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
propFaces.assignRegion(region=RegionFace['_IM_MAGNET_4'])
magnetFaces=magnetFaces.union(propFaces)
CoordSysPropagated(name='_IM_CART_4 : Inner magnet - Reference cartesian coordinate system',
                  visibility=Visibility['VISIBLE'],
                  transf=Transf['_IM_magnetRot'],
                  coordSys=CoordSys['_IM_CART_3'])
## _IM_MAGNET_5 regions
RegionFace(name='_IM_MAGNET_5 : _IM_MAGNET_5 : _IM_MAGNET_5', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_FB6N']), 
           color=Color['NORTH_MAGNET'], visibility=Visibility['VISIBLE'])
orientRegSurfMaterial(region=RegionFace['_IM_MAGNET_5'], 
                      coordSys=CoordSys['_IM_CART_4'], orientation='Direction', angle='16.25')
RegionFace['_IM_MAGNET_5'].mechanicalSet=MechanicalSet['ROTOR']
propFaces=PyOcList(session,Face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-33.496264520363795,5.830974462456325], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
propFaces.assignRegion(region=RegionFace['_IM_MAGNET_5'])
magnetFaces=magnetFaces.union(propFaces)
airFaces=airFaces.complement(magnetFaces)
## Inner magnet regions
INNER_MAGNET_Faces=PyOcList(session,Face)
## Yoke regions
RegionFace(name='_IM_YOKE : Yoke : Yoke', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_ST52_IRON']), 
           color=Color['YOKE'], visibility=Visibility['VISIBLE'])
RegionFace['_IM_YOKE'].mechanicalSet=MechanicalSet['ROTOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[26.486148152855097,12.989763509202552], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[13.792552549716216,26.077106706138174], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-4.16932933579524,29.203881469586833], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-20.53866912532494,21.17576611507655], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-29.062935392668585,5.05922784242534], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
symFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[29.062935392668578,5.059227842425335], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
regionFaces=regionFaces.union(symFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[20.538669125324937,21.17576611507654], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[4.1693293357952435,29.203881469586825], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-13.792552549716211,26.077106706138174], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-26.486148152855097,12.989763509202556], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
regionFaces.assignRegion(region=RegionFace['_IM_YOKE'])
INNER_MAGNET_Faces=INNER_MAGNET_Faces.union(regionFaces)
airFaces=airFaces.complement(INNER_MAGNET_Faces)
## Outer slot regions
OUTER_SLOT_Faces=PyOcList(session,Face)
## Yoke regions
RegionFace(name='_OS_YOKE : Yoke : Yoke', 
           magneticDC2D=MagneticDC2DFaceLaminatedNonConducting(sheetIronMaterial=Material['_U_M400_50A'],
                                              stackingFactor='0.97'), 
           color=Color['YOKE'], visibility=Visibility['VISIBLE'])
RegionFace['_OS_YOKE'].mechanicalSet=MechanicalSet['STATOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[56.212766798277215,21.024589335115753], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[38.16938939676064,46.31421186748423], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[9.898554930792994,59.19397873187639], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-21.024589335115742,56.21276679827723], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-46.314211867484225,38.16938939676066], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-59.19397873187639,9.898554930793011], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
symFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[59.1939787318764,9.89855493079297], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
regionFaces=regionFaces.union(symFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[46.314211867484254,38.16938939676062], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[21.024589335115788,56.212766798277215], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-9.898554930792951,59.19397873187641], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-38.169389396760614,46.31421186748427], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-56.212766798277215,21.024589335115806], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
regionFaces.assignRegion(region=RegionFace['_OS_YOKE'])
OUTER_SLOT_Faces=OUTER_SLOT_Faces.union(regionFaces)
## Tooth regions
RegionFace(name='_OS_TOOTH : Tooth : Tooth', 
           magneticDC2D=MagneticDC2DFaceLaminatedNonConducting(sheetIronMaterial=Material['_U_M400_50A'],
                                              stackingFactor='0.97'), 
           color=Color['YOKE'], visibility=Visibility['VISIBLE'])
RegionFace['_OS_TOOTH'].mechanicalSet=MechanicalSet['STATOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[43.22259458220989,22.643822184505577], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[26.109953833416622,41.22142254166441], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[2.0011720405454803,48.75377601792219], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-22.643822184505563,43.222594582209894], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-41.2214225416644,26.109953833416636], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-48.75377601792219,2.001172040545498], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
symFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[48.753776017922206,2.0011720405454594], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
regionFaces=regionFaces.union(symFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[41.22142254166444,26.10995383341661], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[22.643822184505602,43.222594582209894], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-2.0011720405454483,48.75377601792221], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-26.109953833416604,41.221422541664445], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-43.22259458220989,22.643822184505616], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
regionFaces.assignRegion(region=RegionFace['_OS_TOOTH'])
OUTER_SLOT_Faces=OUTER_SLOT_Faces.union(regionFaces)
## Tooth foot regions
RegionFace(name='_OS_TOOTH_FOOT : Tooth foot : Tooth foot', 
           magneticDC2D=MagneticDC2DFaceLaminatedNonConducting(sheetIronMaterial=Material['_U_M400_50A'],
                                              stackingFactor='0.97'), 
           color=Color['YOKE'], visibility=Visibility['VISIBLE'])
RegionFace['_OS_TOOTH_FOOT'].mechanicalSet=MechanicalSet['STATOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[34.046199676905715,17.44808593825234], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[20.76083085339173,32.13358550839342], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[1.9126141685122988,38.208916791644064], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-17.448085938252326,34.046199676905715], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-32.13358550839341,20.760830853391738], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-38.20891679164406,1.912614168512313], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
symFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[38.20891679164407,1.9126141685122775], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
regionFaces=regionFaces.union(symFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[32.13358550839344,20.760830853391717], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[17.448085938252362,34.046199676905715], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-1.912614168512265,38.20891679164408], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-20.76083085339171,32.13358550839345], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-34.046199676905715,17.448085938252376], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
regionFaces.assignRegion(region=RegionFace['_OS_TOOTH_FOOT'])
OUTER_SLOT_Faces=OUTER_SLOT_Faces.union(regionFaces)
airFaces=airFaces.complement(OUTER_SLOT_Faces)
## Airgap Region
airgapFaces=PyOcList(session,Face)
## Inner regions
RegionFace(name='_AG_INNER : Inner : Inner', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['_AG_INNER'].mechanicalSet=MechanicalSet['ROTOR']
## Outer regions
RegionFace(name='_AG_OUTER : Outer : Outer', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['_AG_OUTER'].mechanicalSet=MechanicalSet['STATOR']
airgapPointSet=Point.selectByCoordinates(coordinates=[36.0,0.0], coordSys=CoordSys['XY1'])
airgapFaceSet=Face.selectByRelation(formule='Face.edge Line.extrema',entities=airgapPointSet)
Fmin=None
Fmax=None
srmin=1e16
srmax=0
for f in airgapFaceSet:
    tP = Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',entities=f)
    for p in tP:
        coo = p.globalCoordinates
        sr = coo[0]**2+coo[1]**2+coo[2]**2
        if sr > srmax:
            srmax=sr
            Fmax=f
        if sr < srmin:
            srmin=sr
            Fmin=f
airgapFaceSet = [Fmin, Fmax]
face=airgapFaceSet[0]
face.assignRegion(region=RegionFace['_AG_INNER'])
airFaces=airFaces.complement(face)
face=airgapFaceSet[1]
face.assignRegion(region=RegionFace['_AG_OUTER'])
airFaces=airFaces.complement(face)
## Winding regions
windingFaces=PyOcList(session,Face)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[50.44586410132619,18.58214217955384], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[42.09502936683361,15.017809704466151], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[18.58214217955387,50.445864101326194], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[15.017809704466176,42.095029366833614], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_1_PP_1_GO : Winding phase 1 pp 1 - Positive direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='2*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                        electricComponent=CoilConductor['PHASE_1_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_1_POS'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_1_PP_1_GO'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_1_PP_1_GO'])
windingFaces=windingFaces.union(faces)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[41.31553923489108,34.396328737829], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[34.053319396684984,28.946459952496795], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[34.39632873782901,41.315539234891055], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[28.94645995249681,34.05331939668496], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_1_PP_1_RET : Winding phase 1 pp 1 - Negative direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='2*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                              electricComponent=CoilConductor['PHASE_1_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_1_NEG'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_1_PP_1_RET'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_1_PP_1_RET'])
windingFaces=windingFaces.union(faces)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[-18.582142179553834,50.445864101326194], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[-15.017809704466138,42.09502936683362], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[-9.130324866435103,52.97847091738287], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[-8.041709970148622,43.964269656962976], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_2_PP_1_GO : Winding phase 2 pp 1 - Positive direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='2*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                        electricComponent=CoilConductor['PHASE_2_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_2_POS'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_2_PP_1_GO'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_2_PP_1_GO'])
windingFaces=windingFaces.union(faces)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[-34.396328737828995,41.31553923489109], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[-28.94645995249679,34.053319396685], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[9.130324866435135,52.97847091738285], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[8.041709970148656,43.964269656962955], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_2_PP_1_RET : Winding phase 2 pp 1 - Negative direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='2*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                              electricComponent=CoilConductor['PHASE_2_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_2_NEG'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_2_PP_1_RET'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_2_PP_1_RET'])
windingFaces=windingFaces.union(faces)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[-41.31553923489105,34.39632873782902], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[-34.053319396684955,28.94645995249682], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_3_PP_1_GO : Winding phase 3 pp 1 - Positive direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='1*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                        electricComponent=CoilConductor['PHASE_3_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_3_POS'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_3_PP_1_GO'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_3_PP_1_GO'])
windingFaces=windingFaces.union(faces)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[-50.445864101326194,18.58214217955388], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[-42.095029366833614,15.017809704466188], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[-52.97847091738285,9.130324866435153], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[-43.964269656962955,8.04170997014867], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[52.978470917382865,9.130324866435117], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[43.96426965696296,8.041709970148634], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_3_PP_1_RET : Winding phase 3 pp 1 - Negative direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='3*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                              electricComponent=CoilConductor['PHASE_3_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_3_NEG'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_3_PP_1_RET'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_3_PP_1_RET'])
windingFaces=windingFaces.union(faces)
airFaces=airFaces.complement(windingFaces)
## Infinite box regions
RegionFace['INFINITE'].mechanicalSet=MechanicalSet['STATOR']
infiniteFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['INFINITE'])
RegionFace['INFINITE'].magneticDC2D=MagneticDC2DFaceVacuum()
airFaces=airFaces.complement(infiniteFaces)
## Air regions
Finf=PyOcList(pyEntity=Face)
Fsup=PyOcList(pyEntity=Face)
r=0.036000000000000004
rr=r**2
for f in airFaces:
    tP = Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',entities=f)
    coo = tP[0].globalCoordinates
    pr = coo[0]**2+coo[1]**2
    if pr >= rr:
        Fsup.add(f)
    else:
        Finf.add(f)
faceSetTab = [Finf, Fsup]
rotorAirFaceSet=faceSetTab[0]
statoAirFaceSet=faceSetTab[1]
## Air regions
RegionFace(name='AIR_ROTOR : Air : Air', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['AIR_ROTOR'].mechanicalSet=MechanicalSet['ROTOR']
if len(rotorAirFaceSet)>0 : rotorAirFaceSet.assignRegion(region=RegionFace['AIR_ROTOR'])
## Air regions
RegionFace(name='AIR_STATOR : Air : Air', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['AIR_STATOR'].mechanicalSet=MechanicalSet['STATOR']
if len(statoAirFaceSet)>0 : statoAirFaceSet.assignRegion(region=RegionFace['AIR_STATOR'])
Material['_U_FB6N'].propertyBH=PropertyBhMagnetOneDirection(br='0.44', mur='1.354')
## Mesh
## Mesh
## Mesh - Geometric parameter
ParameterGeom(name='AG_MESH_COEF : Airgap mesh coefficient', expression='1.5')
## Mesh - General
AidedMesh[1].aidedMeshState=AidedMeshActivated(meshPoint=MeshPointAssigned(type=MeshPointDynamic()),
                                               meshDeviation=MeshDeviationAssignedExcludeIB(type=MeshDeviationExcludeIBRelative(value=0.1)),
                                               meshRelaxation=MeshRelaxation(lineMeshRelaxation=LineMeshRelaxationAssigned(type=LineMeshRelaxationHigh()),
                                                                             faceMeshRelaxation=FaceMeshRelaxationAssigned(type=FaceMeshRelaxationHigh())))
RelaxFaceInactive(name='INACTIVFACERELAXATION : Inactive face relaxation', color=Color['Turquoise'])
RelaxLineInactive(name='INACTIVLINERELAXATION : Inactive line relaxation', color=Color['Turquoise'])
## Mesh - Infinite
infiniteFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['INFINITE'])
infiniteFaces.meshGenerator=None
infiniteFaces.relaxation=RelaxFace['INACTIVFACERELAXATION']
infiniteLines=Line.selectByRelation(formule='inv.Face.edge',entities=infiniteFaces)
infiniteLines.relaxation=RelaxLine['INACTIVLINERELAXATION']
MeshPoint(name='INFINITEMESHPOINT : Infinite box mesh - Point discretization', lengthUnit=LengthUnit['MILLIMETER'], value='(_OS_OD+2*_L_EX)*0.1', color=Color['White'])
infinitePoints=Point.selectByRelation(formule='inv.Line.extrema',entities=infiniteLines)
if len(infinitePoints)>0 : infinitePoints.mesh=MeshPoint['INFINITEMESHPOINT']
boxLines=Line.selectByRelation(formule='Line.mesh', entities=MeshLine['INFINITE_BOX_MESH_GEN'])
for line in boxLines:
    if Point.selectByRelation(formule='inv.Line.extrema',entities=line)[0].globalCoordinates[0]<0 or Point.selectByRelation(formule='inv.Line.extrema',entities=line)[1].globalCoordinates[0]<0:
        boxLines=boxLines.complement(line)
boxLines.mesh=None
## Mesh - Airgap
AidedMesh[1].aidedMeshState=AidedMeshActivated(meshPoint=MeshPointAssigned(type=MeshPointDynamic()),
                                               meshDeviation=MeshDeviationAssignedExcludeIB(type=MeshDeviationExcludeIBRelative(value=0.1)),
                                               meshRelaxation=MeshRelaxation(lineMeshRelaxation=LineMeshRelaxationAssigned(type=LineMeshRelaxationHigh()),
                                                                             faceMeshRelaxation=FaceMeshRelaxationAssigned(type=FaceMeshRelaxationHigh())))
airgapFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['_AG_INNER','_AG_OUTER'])
airgapFaces.relaxation=RelaxFace['INACTIVFACERELAXATION']
airgapLines=Line.selectByRelation(formule='inv.Face.edge',entities=airgapFaces)
airgapLine1=Line.selectByCoordinates(coordinates=[-35.75000000000001,4.378112306951789E-15])
airgapLines=airgapLines.complement(airgapLine1)
airgapLine2=Line.selectByCoordinates(coordinates=[-36.25,4.4393446469091554E-15])
airgapLines=airgapLines.complement(airgapLine2)
airgapLines.mesh=None
airgapLines.relaxation=RelaxLine['INACTIVLINERELAXATION']
MeshPoint(name='AIRGAPMESHPOINT : Airgap mesh - Point discretization', lengthUnit=LengthUnit['MILLIMETER'], value='(_OS_ID-_IM_OD)/2*AG_MESH_COEF', color=Color['White'])
airgapPoints=Point.selectByRelation(formule='inv.Line.extrema',entities=airgapLines)
if len(airgapPoints)>0 : airgapPoints.mesh=MeshPoint['AIRGAPMESHPOINT']
MeshLineRelativeDeviation(name='MESHLINE_DEFLR : Airgap mesh - Line deflection', color=Color['White'], relativeDeviationValue=0.1)
airgapMeshPointValue=MeshPoint['AIRGAPMESHPOINT'].value
ParameterGeom(name='TMP : TMP', expression=airgapMeshPointValue)
advanceMode()
ListeLineSegment = []
for i in Line[ALL] : 
    if int(i.coefficients[0]) == 1 :
        ListeLineSegment.append(i)
advanceMode()
ListeLineRegions=Line.selectByRelation(formule='inv.Face.edge Face.region',entities=RegionFace['_AG_INNER','_AG_OUTER'])
ListeInter = [ e for e in ListeLineRegions if not e in ListeLineSegment]
for e in ListeInter :
    res = e.computeLengthLines()
    if ( res[0] < 2*float(ParameterGeom['TMP'].value)/1000 ) :
        e.mesh=MeshLine['MESHLINE_DEFLR']
ParameterGeom['TMP'].delete()
## Mesh - Stator
RelaxFaceUser(name='STATORTOOTHFACERELAXATION : Stator tooth mesh - Face relaxation', color=Color['Turquoise'], r=0.25)
RelaxLineUser(name='STATORTOOTHLINERELAXATION : Stator tooth mesh - Line relaxation', color=Color['Turquoise'], r=0.15)
toothFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['_OS_TOOTH'])
toothFaces.relaxation=RelaxFace['STATORTOOTHFACERELAXATION']
toothLines=Line.selectByRelation(formule='inv.Face.edge',entities=toothFaces)
toothLines.relaxation=RelaxLine['STATORTOOTHLINERELAXATION']
yokeLines=Line.selectByRelation(formule='inv.Face.edge Face.region',entities=RegionFace['_OS_YOKE'])
airLines=Line.selectByRelation(formule='inv.Face.edge Face.region',entities=RegionFace['AIR_STATOR'])
interfaceLines=yokeLines.intersection(airLines)
interfaceLines.mesh=None
yokeFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['_OS_YOKE'])
yokeFaces.relaxation=RelaxFace['STATORTOOTHFACERELAXATION']
yokeLine=Line.selectByCoordinates(coordinates=[62.4,0.0])
yokeLine.relaxation=RelaxLine['STATORTOOTHLINERELAXATION']
meshFaces()
generateSecondOrderElements()
## Parameters
## Initial position parameters
VariationParameterFormula(name='ROTOR_INIT_POS : Rotor initial position', formula='45.124')
## Winding parameters
VariationParameterFormula(name='N_LAYER : Winding layer number', formula='2')
VariationParameterFormula(name='LAYER_TYPE : Winding bundle layout', formula='2')
VariationParameterFormula(name='COIL_PITCH : Winding coil pitch', formula='1')
VariationParameterFormula(name='REPRESENTED_POLE_NUMBER : Represented pole number', formula='5')
## Static parameters
VariationParameterPilot(name='CTRL_ANGLE_PILOT : Control angle', referenceValue=0.0)
VariationParameterFormula(name='CTRL_ANGLE : Control angle', formula='CTRL_ANGLE_PILOT')
VariationParameterPilot(name='IPK_PILOT : IPK', referenceValue=0.0)
VariationParameterFormula(name='IPK : IPK', formula='IPK_PILOT')
VariationParameterPilot(name='BETA_PILOT : Beta', referenceValue=0.0)
VariationParameterFormula(name='BETA : Beta', formula='BETA_PILOT')
VariationParameterFormula(name='TETA_PARK : Park Teta', formula='_IM_PN/2*(AngPos(ROTOR)-ROTOR_INIT_POS)')
VariationParameterPilot(name='K_ABC : K_ABC', referenceValue=0.0)
VariationParameterFormula(name='KDQ_ABC : K_DQ_ABC', formula='1-K_ABC')
VariationParameterPilot(name='KDQ_PSI : K_DQ_PSI', referenceValue=0.0)
VariationParameterFormula(name='KDQ_BET : K_DQ_ABC', formula='1-KDQ_PSI')
VariationParameterPilot(name='KDQ_PIL : K_DQ_PILOT', referenceValue=0.0)
VariationParameterFormula(name='KDQ_ANG : K_DQ_ANGLE', formula='1-KDQ_PIL')
VariationParameterFormula(name='K_PARK : K_PARK', formula='2/3')
VariationParameterPilot(name='ID_PILOT : ID', referenceValue=0.0)
VariationParameterFormula(name='ID : IQ', formula='KDQ_ANG*IPK*(KDQ_BET*Cosd(BETA)-KDQ_PSI*Sind(CTRL_ANGLE))+KDQ_PIL*ID_PILOT')
VariationParameterPilot(name='IQ_PILOT : IQ', referenceValue=0.0)
VariationParameterFormula(name='IQ : IQ', formula='KDQ_ANG*IPK*(KDQ_BET*Sind(BETA)+KDQ_PSI*Cosd(CTRL_ANGLE))+KDQ_PIL*IQ_PILOT')
VariationParameterFormula(name='C1 : Park Coefficient', formula='Cosd(TETA_PARK-0.0)')
VariationParameterFormula(name='S1 : Park Coefficient', formula='Sind(TETA_PARK-0.0)')
VariationParameterPilot(name='J1_PILOT : Machine Phase current', referenceValue=0.0)
VariationParameterFormula(name='J1 : Machine Phase current', formula='KDQ_ABC*(C1*ID-S1*IQ)+K_ABC*J1_PILOT')
CoilConductor['PHASE_1_PP_1'].rmsModulus='J1/1'
VariationParameterFormula(name='C2 : Park Coefficient', formula='Cosd(TETA_PARK-120.0)')
VariationParameterFormula(name='S2 : Park Coefficient', formula='Sind(TETA_PARK-120.0)')
VariationParameterPilot(name='J2_PILOT : Machine Phase current', referenceValue=0.0)
VariationParameterFormula(name='J2 : Machine Phase current', formula='KDQ_ABC*(C2*ID-S2*IQ)+K_ABC*J2_PILOT')
CoilConductor['PHASE_2_PP_1'].rmsModulus='J2/1'
VariationParameterFormula(name='C3 : Park Coefficient', formula='Cosd(TETA_PARK-240.0)')
VariationParameterFormula(name='S3 : Park Coefficient', formula='Sind(TETA_PARK-240.0)')
VariationParameterPilot(name='J3_PILOT : Machine Phase current', referenceValue=0.0)
VariationParameterFormula(name='J3 : Machine Phase current', formula='KDQ_ABC*(C3*ID-S3*IQ)+K_ABC*J3_PILOT')
CoilConductor['PHASE_3_PP_1'].rmsModulus='J3/1'
## Sensors
SensorPredefinedMagneticFlux(name='S1_1 : Magnetic flux linkage - Phase 1 pp 1 - Coil conductor', support=ComputationSupportCoilConductorMagneticFlux(coilConductor=[CoilConductor['PHASE_1_PP_1']]))
VariationParameterFormula(name='MAG_FLUX_PH1 : Magnetic flux linkage - Phase 1', formula='(S1_1)/1')
SensorPredefinedMagneticFlux(name='S2_1 : Magnetic flux linkage - Phase 2 pp 1 - Coil conductor', support=ComputationSupportCoilConductorMagneticFlux(coilConductor=[CoilConductor['PHASE_2_PP_1']]))
VariationParameterFormula(name='MAG_FLUX_PH2 : Magnetic flux linkage - Phase 2', formula='(S2_1)/1')
SensorPredefinedMagneticFlux(name='S3_1 : Magnetic flux linkage - Phase 3 pp 1 - Coil conductor', support=ComputationSupportCoilConductorMagneticFlux(coilConductor=[CoilConductor['PHASE_3_PP_1']]))
VariationParameterFormula(name='MAG_FLUX_PH3 : Magnetic flux linkage - Phase 3', formula='(S3_1)/1')
## Static parameters
VariationParameterFormula(name='PHI_D : PHI_D', formula='K_PARK*(C1*MAG_FLUX_PH1+C2*MAG_FLUX_PH2+C3*MAG_FLUX_PH3)')
VariationParameterFormula(name='PHI_Q : PHI_Q', formula='K_PARK*(-S1*MAG_FLUX_PH1-S2*MAG_FLUX_PH2-S3*MAG_FLUX_PH3)')
VariationParameterFormula(name='TORQUE_PARK : TORQUE_PARK', formula='_IM_PN/2/K_PARK*(PHI_D*IQ-PHI_Q*ID)')
VariationParameterFormula(name='TORQUE_VIRTUAL_WORKS : TORQUE_VIRTUAL_WORKS', formula='TorqueElecMag(ROTOR)')
## Region sensors
SensorOperator(name='B_IM_MAGNET', operator=avgOperator(), spatialFormula='ModV(B)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_IM_MAGNET_1'],RegionFace['_IM_MAGNET_2'],RegionFace['_IM_MAGNET_3'],RegionFace['_IM_MAGNET_4'],RegionFace['_IM_MAGNET_5']]))
SensorOperator(name='H_IM_MAGNET', operator=avgOperator(), spatialFormula='ModV(H)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_IM_MAGNET_1'],RegionFace['_IM_MAGNET_2'],RegionFace['_IM_MAGNET_3'],RegionFace['_IM_MAGNET_4'],RegionFace['_IM_MAGNET_5']]))
SensorIntegralFace(name='B_stator_tooth_int', spatialFormula='ModV(B)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_TOOTH']]))
SensorIntegralFace(name='B_stator_tooth_surf', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_TOOTH']]))
SensorOperator(name='B_stator_tooth_max', operator=maxOperator(), spatialFormula='ModV(B)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_OS_TOOTH']]))
SensorIntegralFace(name='B_stator_foot_tooth_int', spatialFormula='ModV(B)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_TOOTH_FOOT']]))
SensorIntegralFace(name='B_stator_foot_tooth_surf', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_TOOTH_FOOT']]))
SensorOperator(name='B_stator_foot_tooth_max', operator=maxOperator(), spatialFormula='ModV(B)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_OS_TOOTH_FOOT']]))
SensorIntegralFace(name='B_stator_yoke_int', spatialFormula='ModV(B)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_YOKE']]))
SensorIntegralFace(name='B_stator_yoke_surf', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_YOKE']]))
SensorOperator(name='B_stator_yoke_max', operator=maxOperator(), spatialFormula='ModV(B)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_OS_YOKE']]))
SensorIntegralFace(name='B_rotor_yoke_int', spatialFormula='ModV(B)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_YOKE']]))
SensorIntegralFace(name='B_rotor_yoke_surf', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_YOKE']]))
SensorOperator(name='B_rotor_yoke_max', operator=maxOperator(), spatialFormula='ModV(B)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_IM_YOKE']]))
SensorPonctual(name='B_airgap', evaluationMode=None, spatialFormula='Comp(1,VLCS(_OS_POLAR,B))', coordSys=CoordSys['XY1'],
               uvw=['(_IM_OD+_OS_ID*3)/8*Cosd(360.0/_OS_SN+_VS)', '(_IM_OD+_OS_ID*3)/8*Sind(360.0/_OS_SN+_VS)'], regionFace='_AG_OUTER', mechanicalSet=MechanicalSet['STATOR'])
## Magnet sensors
SensorIntegralFace(name='BR1_IM_MAGNET_0', spatialFormula='Valid(Abs(H*Br/ModV(Br)),0,131300.0)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_1']]))
SensorIntegralFace(name='BR23_IM_MAGNET_0', spatialFormula='Valid(Abs(H*Br/ModV(Br)),236340.0,1.0E10)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_1']]))
SensorIntegralFace(name='SURFACE_IM_MAGNET_0', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_1']]))
SensorIntegralFace(name='BR1_IM_MAGNET_1', spatialFormula='Valid(Abs(H*Br/ModV(Br)),0,131300.0)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_2']]))
SensorIntegralFace(name='BR23_IM_MAGNET_1', spatialFormula='Valid(Abs(H*Br/ModV(Br)),236340.0,1.0E10)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_2']]))
SensorIntegralFace(name='SURFACE_IM_MAGNET_1', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_2']]))
SensorIntegralFace(name='BR1_IM_MAGNET_2', spatialFormula='Valid(Abs(H*Br/ModV(Br)),0,131300.0)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_3']]))
SensorIntegralFace(name='BR23_IM_MAGNET_2', spatialFormula='Valid(Abs(H*Br/ModV(Br)),236340.0,1.0E10)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_3']]))
SensorIntegralFace(name='SURFACE_IM_MAGNET_2', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_3']]))
SensorIntegralFace(name='BR1_IM_MAGNET_3', spatialFormula='Valid(Abs(H*Br/ModV(Br)),0,131300.0)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_4']]))
SensorIntegralFace(name='BR23_IM_MAGNET_3', spatialFormula='Valid(Abs(H*Br/ModV(Br)),236340.0,1.0E10)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_4']]))
SensorIntegralFace(name='SURFACE_IM_MAGNET_3', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_4']]))
SensorIntegralFace(name='BR1_IM_MAGNET_4', spatialFormula='Valid(Abs(H*Br/ModV(Br)),0,131300.0)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_5']]))
SensorIntegralFace(name='BR23_IM_MAGNET_4', spatialFormula='Valid(Abs(H*Br/ModV(Br)),236340.0,1.0E10)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_5']]))
SensorIntegralFace(name='SURFACE_IM_MAGNET_4', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_MAGNET_5']]))
## Solving
VariationParameter['K_ABC'].referenceValue=0.0
VariationParameter['KDQ_PIL'].referenceValue=0.0
VariationParameter['KDQ_PSI'].referenceValue=1.0
SolvingOptions['SOLVING_OPTIONS'].newtonRaphsonParameters=ParametersNewtonRaphson(precisionType=ParametersNewtonRaphsonThresholdGlobal(precision=1.0E-6,
                                                                                                                                       maximumIterationNumber=100,
                                                                                                                                       looseParams=ParametersNewtonRaphsonThresholdLoosenessDeactivated(),
                                                                                                                                       strengtheningParams=ParametersNewtonRaphsonThresholdStrengtheningDeactivated()),
                                                                                  stopSolve='stopTransientSolving',
                                                                                  relaxationFactorComputationMethod=ParametersNewtonRaphsonRelaxationFactorComputationMethodAutomatic())
Scenario(name='Scenario_1', adaptive=InactivatedAdaptive())
Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'], intervals=[IntervalStepNumber(minValue=45.124, maxValue=57.123999999999995, stepNumber=30)]))
Scenario['Scenario_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['IPK_PILOT'], value=7.997189288685059))
Scenario['Scenario_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['CTRL_ANGLE_PILOT'], value=5.31062191164525E-4))
Scenario['Scenario_1'].solve(projectName='PROJECT_WP_RIPPLE_TORQUE.FLU')
## Post processing
dataFile=open('.\\data\\data.txt', "w")
EvolutiveCurve2D(name='CURVE_RIPPLE_TORQUE_VS_POSITION', evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'], limitMin=45.124, limitMax=57.123999999999995)    ,
    SetParameterFixed(paramEvol=VariationParameter['IPK_PILOT'], currentValue=7.997189288685059),
    SetParameterFixed(paramEvol=VariationParameter['CTRL_ANGLE_PILOT'], currentValue=5.31062191164525E-4)]),
                 formula=['TORQUE_VIRTUAL_WORKS'])
CurveVariation2D['CURVE_RIPPLE_TORQUE_VS_POSITION'].exportTXT(txtFile='.\\data\\CURVE_RIPPLE_TORQUE_VS_POSITION.txt', mode='replace')
SpectrumAnalysis(curve=Curve2d['CURVE_RIPPLE_TORQUE_VS_POSITION'], component=Curve2d['CURVE_RIPPLE_TORQUE_VS_POSITION'].y[0].axisLabel, cycle=FullCycle(),
                 numberHarmonics=100, computeDCComponent=Continue(), scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='CURVE_RIPPLE_TORQUE_VS_POSITION_REBUILT', nameFourierTransform='SPECTRUM_COGGING_TORQUE')
CurveVariation2D['SPECTRUM_COGGING_TORQUE'].exportTXT(txtFile='.\\data\\SPECTRUM_COGGING_TORQUE.txt', mode='replace')
dataName=Curve2d['CURVE_RIPPLE_TORQUE_VS_POSITION'].y[0].minimalValues[0]
dataFile.write('TEST_TORQUE_MIN='+str(dataName)+'\n')
dataName=Curve2d['CURVE_RIPPLE_TORQUE_VS_POSITION'].y[0].maximalValues[0]
dataFile.write('TEST_TORQUE_MAX='+str(dataName)+'\n')
dataName=Curve2d['CURVE_RIPPLE_TORQUE_VS_POSITION'].y[0].meanValues[0]
dataFile.write('TEST_TORQUE_MEAN='+str(dataName)+'\n')
EvolutiveCurve2D(name='CURVE_FLUX_DENSITY_STATOR_VS_POSITION', evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'], limitMin=45.124, limitMax=57.123999999999995)    ,
    SetParameterFixed(paramEvol=VariationParameter['IPK_PILOT'], currentValue=7.997189288685059),
    SetParameterFixed(paramEvol=VariationParameter['CTRL_ANGLE_PILOT'], currentValue=5.31062191164525E-4)]),
                 formula=['B_stator_tooth_max','B_stator_tooth_int/B_stator_tooth_surf','B_stator_foot_tooth_max','B_stator_foot_tooth_int/B_stator_foot_tooth_surf','B_stator_yoke_max','B_stator_yoke_int/B_stator_yoke_surf'])
EvolutiveCurve2D(name='CURVE_FLUX_DENSITY_ROTOR_VS_POSITION', evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'], limitMin=45.124, limitMax=57.123999999999995)    ,
    SetParameterFixed(paramEvol=VariationParameter['IPK_PILOT'], currentValue=7.997189288685059),
    SetParameterFixed(paramEvol=VariationParameter['CTRL_ANGLE_PILOT'], currentValue=5.31062191164525E-4)]),
                 formula=['B_rotor_yoke_max','B_rotor_yoke_int/B_rotor_yoke_surf','B_rotor_web_max','B_rotor_web_int/B_rotor_web_surf','B_rotor_bridge_max','B_rotor_bridge_int/B_rotor_bridge_surf','B_rotor_polecore_max','B_rotor_polecore_int/B_rotor_polecore_surf','B_rotor_poleshoe_max','B_rotor_poleshoe_int/B_rotor_poleshoe_surf','B_rotor_interpole_max','B_rotor_interpole_int/B_rotor_interpole_surf'])
dataName=Curve2d['CURVE_FLUX_DENSITY_STATOR_VS_POSITION'].y[0].maximalValues[0]
dataFile.write('TEST_FLUX_DENSITY_STATOR_TOOTH_MAX='+str(dataName)+'\n')
dataName=Curve2d['CURVE_FLUX_DENSITY_STATOR_VS_POSITION'].y[1].meanValues[0]
dataFile.write('TEST_FLUX_DENSITY_STATOR_TOOTH_MEAN='+str(dataName)+'\n')
dataName=Curve2d['CURVE_FLUX_DENSITY_STATOR_VS_POSITION'].y[2].maximalValues[0]
dataFile.write('TEST_FLUX_DENSITY_STATOR_FOOT_TOOTH_MAX='+str(dataName)+'\n')
dataName=Curve2d['CURVE_FLUX_DENSITY_STATOR_VS_POSITION'].y[3].meanValues[0]
dataFile.write('TEST_FLUX_DENSITY_STATOR_FOOT_TOOTH_MEAN='+str(dataName)+'\n')
dataName=Curve2d['CURVE_FLUX_DENSITY_STATOR_VS_POSITION'].y[4].maximalValues[0]
dataFile.write('TEST_FLUX_DENSITY_STATOR_YOKE_MAX='+str(dataName)+'\n')
dataName=Curve2d['CURVE_FLUX_DENSITY_STATOR_VS_POSITION'].y[5].meanValues[0]
dataFile.write('TEST_FLUX_DENSITY_STATOR_YOKE_MEAN='+str(dataName)+'\n')
dataName=Curve2d['CURVE_FLUX_DENSITY_ROTOR_VS_POSITION'].y[0].maximalValues[0]
dataFile.write('TEST_FLUX_DENSITY_ROTOR_YOKE_MAX='+str(dataName)+'\n')
dataName=Curve2d['CURVE_FLUX_DENSITY_ROTOR_VS_POSITION'].y[1].meanValues[0]
dataFile.write('TEST_FLUX_DENSITY_ROTOR_YOKE_MEAN='+str(dataName)+'\n')
EvolutiveCurve2D(name='CURVE_MAGNET_FIELD_VS_POSITION', evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'], limitMin=45.124, limitMax=57.123999999999995)    ,
    SetParameterFixed(paramEvol=VariationParameter['IPK_PILOT'], currentValue=7.997189288685059),
    SetParameterFixed(paramEvol=VariationParameter['CTRL_ANGLE_PILOT'], currentValue=5.31062191164525E-4)]),
                 formula=['B_IM_MAGNET','H_IM_MAGNET'])
dataList=[]
dataName=Curve2d['CURVE_MAGNET_FIELD_VS_POSITION'].y[0].meanValues[0]
dataList.append(dataName)
dataFile.write('TEST_MAGNET_FLUX_DENSITY_MEAN='+str(dataList)+'\n')
dataList=[]
dataName=Curve2d['CURVE_MAGNET_FIELD_VS_POSITION'].y[1].meanValues[0]
dataList.append(dataName)
dataFile.write('TEST_MAGNET_MAGNETIC_FIELD_STRENGTH_MEAN='+str(dataList)+'\n')
EvolutiveCurve2D(name='CURVE_MAGNET_CAPTOR_VS_POSITION', evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'], limitMin=45.124, limitMax=57.123999999999995)    ,
    SetParameterFixed(paramEvol=VariationParameter['IPK_PILOT'], currentValue=7.997189288685059),
    SetParameterFixed(paramEvol=VariationParameter['CTRL_ANGLE_PILOT'], currentValue=5.31062191164525E-4)]),
                 formula=['BR1_IM_MAGNET_0/SURFACE_IM_MAGNET_0','BR1_IM_MAGNET_1/SURFACE_IM_MAGNET_1','BR1_IM_MAGNET_2/SURFACE_IM_MAGNET_2','BR1_IM_MAGNET_3/SURFACE_IM_MAGNET_3','BR1_IM_MAGNET_4/SURFACE_IM_MAGNET_4','BR23_IM_MAGNET_0/SURFACE_IM_MAGNET_0','BR23_IM_MAGNET_1/SURFACE_IM_MAGNET_1','BR23_IM_MAGNET_2/SURFACE_IM_MAGNET_2','BR23_IM_MAGNET_3/SURFACE_IM_MAGNET_3','BR23_IM_MAGNET_4/SURFACE_IM_MAGNET_4'])
dataList=[]
dataName=Curve2d['CURVE_MAGNET_CAPTOR_VS_POSITION'].y[0].minimalValues[0]
dataList.append(dataName)
dataName=Curve2d['CURVE_MAGNET_CAPTOR_VS_POSITION'].y[1].minimalValues[0]
dataList.append(dataName)
dataName=Curve2d['CURVE_MAGNET_CAPTOR_VS_POSITION'].y[2].minimalValues[0]
dataList.append(dataName)
dataName=Curve2d['CURVE_MAGNET_CAPTOR_VS_POSITION'].y[3].minimalValues[0]
dataList.append(dataName)
dataName=Curve2d['CURVE_MAGNET_CAPTOR_VS_POSITION'].y[4].minimalValues[0]
dataList.append(dataName)
dataFile.write('TEST_MAGNET_DEMAGNETIZATION_PERCENT_1='+str(dataList)+'\n')
dataList=[]
dataName=Curve2d['CURVE_MAGNET_CAPTOR_VS_POSITION'].y[5].maximalValues[0]
dataList.append(dataName)
dataName=Curve2d['CURVE_MAGNET_CAPTOR_VS_POSITION'].y[6].maximalValues[0]
dataList.append(dataName)
dataName=Curve2d['CURVE_MAGNET_CAPTOR_VS_POSITION'].y[7].maximalValues[0]
dataList.append(dataName)
dataName=Curve2d['CURVE_MAGNET_CAPTOR_VS_POSITION'].y[8].maximalValues[0]
dataList.append(dataName)
dataName=Curve2d['CURVE_MAGNET_CAPTOR_VS_POSITION'].y[9].maximalValues[0]
dataList.append(dataName)
dataFile.write('TEST_MAGNET_DEMAGNETIZATION_PERCENT_2='+str(dataList)+'\n')
dataFile.close()
saveProject()
