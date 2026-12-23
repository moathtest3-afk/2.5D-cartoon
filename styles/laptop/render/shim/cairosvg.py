"""svg -> png with resvg (no cairo on Windows)"""
import resvg_py
def svg2png(bytestring=None,write_to=None,output_width=None,output_height=None,**k):
    d=resvg_py.svg_to_bytes(svg_string=bytestring.decode() if isinstance(bytestring,(bytes,bytearray)) else bytestring,width=int(output_width) if output_width else None,skip_system_fonts=True); d=bytes(d)
    if write_to is None: return d
    open(write_to,'wb').write(d)
