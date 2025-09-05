"""."""

from typing import Any

from comfy_api.latest import io

# ==============================================================================
# === TYPE ===
# ==============================================================================

@io.comfytype(io_type="VEC2")
class Vec2(io.ComfyTypeIO):
    # NOTE: I couldn't find any references in core code to POINT io_type. Does this exist?
    Type = Any

@io.comfytype(io_type="VEC3")
class Vec3(io.ComfyTypeIO):
    # NOTE: I couldn't find any references in core code to POINT io_type. Does this exist?
    Type = Any

@io.comfytype(io_type="VEC4")
class Vec4(io.ComfyTypeIO):
    # NOTE: I couldn't find any references in core code to POINT io_type. Does this exist?
    Type = Any

COZY_TYPE_NUMBER = [io.Boolean, io.Float, io.Int]
COZY_TYPE_VECTOR = [Vec2, Vec3, Vec4]
COZY_TYPE_NUMERICAL = [].extend([COZY_TYPE_NUMBER, COZY_TYPE_VECTOR])
COZY_TYPE_IMAGE = [io.Image, io.Mask]
COZY_TYPE_FULL = [].extend([COZY_TYPE_NUMERICAL, COZY_TYPE_IMAGE])

#COZY_TYPE_NUMBERB = "BOOLEAN,FLOAT,INT,VEC2,VEC3,VEC4,IMAGE,MASK"
#COZY_TYPE_NUMBERF = "FLOAT,BOOLEAN,INT,VEC2,VEC3,VEC4,IMAGE,MASK"
#COZY_TYPE_NUMBERI = "INT,BOOLEAN,FLOAT,VEC2,VEC3,VEC4,IMAGE,MASK"
#COZY_TYPE_VECTOR2 = "VEC2,VEC3,VEC4,BOOLEAN,FLOAT,INT,IMAGE,MASK"
#COZY_TYPE_VECTOR3 = "VEC3,VEC2,VEC4,BOOLEAN,FLOAT,INT,IMAGE,MASK"
#COZY_TYPE_VECTOR4 = "VEC4,VEC2,VEC3,BOOLEAN,FLOAT,INT,IMAGE,MASK"
#COZY_TYPE_IMG     = "IMAGE,BOOLEAN,FLOAT,INT,VEC2,VEC3,VEC4,MASK"
#COZY_TYPE_MASK    = "MASK,BOOLEAN,FLOAT,INT,VEC2,VEC3,VEC4,IMAGE"

#class COZY_TYPE_IMAGEv3(io.MultiType)

# ==============================================================================
# === CLASS ===
# ==============================================================================

class Singleton(type):
    """THERE CAN BE ONLY ONE"""
    _instances = {}

    def __call__(cls, *arg, **kw) -> Any:
        # If the instance does not exist, create and store it
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*arg, **kw)
        return cls._instances[cls]

class CozyBaseNode(io.ComfyNode):
    @classmethod
    def define_schema(cls, prompt:bool=False, extra_png:bool=False, dynprompt:bool=False) -> io.Schema:
        schema = io.Schema(
            #node_id="EmptyChromaRadianceLatentImage",
            #category="latent/chroma_radiance",
            hidden=[
                io.String.Input(id="ident", default="UNIQUE_ID")
            ],
            is_input_list = True,
        )

        if prompt:
            schema.hidden.append(
                #["hidden"]["prompt"] = "PROMPT"
                io.String.Input(id="prompt", default="PROMPT")
            )

        if extra_png:
            schema.hidden.append(
                #["hidden"]["extra_pnginfo"] = "EXTRA_PNGINFO"
                io.String.Input(id="extra_pnginfo", default="EXTRA_PNGINFO")
            )

        if dynprompt:
            schema.hidden.append(
                #["hidden"]["dynprompt"] = "DYNPROMPT"
                io.String.Input(id="dynprompt", default="DYNPROMPT")
            )

        return schema

class CozyImageNode(CozyBaseNode):
    @classmethod
    def define_schema(cls, **kwarg) -> io.Schema:
        schema = super(**kwarg).define_schema
        schema.outputs.extend([
            io.Image().Output(
                display_name="RGBA",
                tooltip="Full channel [RGBA] image. If there is an alpha, the image will be masked out with it when using this output."
            ),
            io.Image().Output(
                display_name="RGB",
                tooltip="Three channel [RGB] image. There will be no alpha."
            ),
            io.Mask().Output(
                display_name="MASK",
                tooltip="Single channel mask output."
            ),
        ])
        return schema
