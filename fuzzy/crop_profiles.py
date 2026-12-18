"""Editable demonstration crop profiles. Shared starter thresholds are not field validated."""
SHARED_SOIL = {'low':[0,0,20,40], 'medium':[25,45,65], 'high':[55,75,100,100]}
CROP_PROFILES = {
    crop: {'soil_membership':SHARED_SOIL, 'soil_measurement_note':('Simplified field-water-status proxy; not a paddy water-depth measurement.' if crop=='Rice' else 'Shared simulated soil-moisture percentage thresholds; validate locally.')}
    for crop in ('Tomato','Rice','Wheat','Maize')
}
