.. keywords
   currents, movers, CATS, hyrodynamic model

.. title:: Component Movers

The component mover is essentially a wind-driven current. The mover can have one or two current patterns, which must be in the form of CATS currents, which are scaled by a constant or time-dependent wind. Each pattern can be scaled by the component of the wind in a given direction. Typically there might be a pattern driven by the alongshore component of the wind and another pattern driven by the cross-shore component. The wind is scaled to a reference point in the current pattern which has a userspecified value for a given wind speed.

These movers cannot be created directly in WebGNOME. However, the settings can be modified.

The **Name** can be specified to explain the type of scaling -- e.g. wind driven current.

Set **Scale by** to scale linearly by wind speed or by the square of the wind speed (i.e., wind stress) The scaling will be applied uniformly across the grid based on the value specified at the reference point.

The **Scale Reference Point** is entered as (longitude,latitude,0).

Individual current patterns have additional scaling parameters. See the |old_tech_doc| for more details.

.. |old_tech_doc| raw:: html

   <a href="https://response.restoration.noaa.gov/sites/default/files/GNOME_Tech_Doc.pdf" target="_blank">2012 GNOME tech documetation</a>