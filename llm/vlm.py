import os
import base64
from PIL import Image
from io import BytesIO
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.runnables import RunnableLambda

from .llm import LCEL
from .utils import mapping_format

class VLM(LCEL):
    def img_encoding(self, img_path: str):
        ext = os.path.splitext(img_path)[1].lower()
        fmt = mapping_format(ext)
        image = Image.open(img_path)

        buffer = BytesIO()
        image.save(buffer, format=fmt)
        img_b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

        return {
            "type": "image_url",
            "image_url": {"url": f"data:image/{ext[1:]};base64,{img_b64}"}
        }
    
    def _set_prompt(self):
        """invoke 시점에 img_path를 받아 메시지 구성"""
        return RunnableLambda(lambda inputs: [
            SystemMessage(content=self.template),
            HumanMessage(content=[self.img_encoding(inputs["img_path"])]),
        ])