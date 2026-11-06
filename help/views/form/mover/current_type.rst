.. keywords
   currents, movers, roms, fvcom, cats, hyrodynamic model

.. title:: Adding Currents to the Model

Choose **Load NetCDF Surface Currents** to load ocean current data or model output on a regular, curvilinear, or triangular grid in NetCDF format.
Most CF-compliant files with the necessary variables should be compatible. Typical output from ROMS or any UGRID/SGRID compliant format should be supported.


The **Load NOAA Emergency Response Model (CATS) output** is for loading the hydrodynamic model used by the NOAA Emergency Response Division.

To select currents from available operational ocean models, choose **Select Currents for Specified Region**.

Choose **Load Deprecated ASCII Formats** for files using the PtCur, GridCur, or GridCurTime formats.

For more information on any of these formats, see the |file_formats_link|.

.. |file_formats_link| raw:: html

   <a href="https://response.restoration.noaa.gov/oil-and-chemical-spills/oil-spills/response-tools/gnome-references.html#dataformats" target="_blank">GNOME supported file formats document</a>


