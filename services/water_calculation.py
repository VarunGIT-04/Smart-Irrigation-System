def water_volume_litres(depth_mm,area_m2,efficiency=1.0):
 d,a,e=map(float,(depth_mm,area_m2,efficiency))
 if d<0 or a<=0 or not 0<e<=1: raise ValueError('Depth must be non-negative, area positive and efficiency in (0, 1].')
 return (d/e)*a # 1 mm over 1 m² equals 1 litre
