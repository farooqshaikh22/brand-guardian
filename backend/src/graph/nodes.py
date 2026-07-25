import os 
import re
import json
import logging
from typing import Dict, Any, List
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import AzureSearch
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings

## state schema
from state import VideoAuditState, Complianceissue

## import service
from services.video_indexer import VideoIndexerService

## configure the logging
logger = logging.getLogger("brand-guardian")
logging.basicConfig(level=logging.INFO)

## Node:1 Video Indexer

def index_video_node(state: VideoAuditState)-> Dict[str, Any]:
    """
    Download the youtube video from the URL
    Upload to the Azure video Indexer
    Extract the insights
    """
    video_url = state.get("video_url")
    video_id_input = state.get("video_id", "vid_demo") 
    logger.info(f"------[Node:Indexer] Processing : {video_url}")
    
    local_filename = "temp_audit_video.mp4"
    
    try:
        vi_service = VideoIndexerService()
        #download
        if "youtube.com" in video_url or "youtube.be" in video_url:
            local_path = vi_service.download_youtube_video(video_url, output_path=local_filename)
        
        else:
            raise Exception("Please provide a valid Youtube URL")
        #upload
        azure_video_id = vi_service.upload_video(local_path, video_name=video_id_input)
        logger.info(f"Upload Success. Azure Id :{azure_video_id}")
        
        #cleanup
        if os.path.exists(local_path):
            os.remove(local_path)
            
        # wait
        raw_insights = vi_service.wait_for_processing(azure_video_id)
        
        # extract
        clean_data = vi_service.extract_data(raw_insights)
        logger.info(f"----[NODE: Indexer] Extraction complete----------")
        
        return clean_data
    except Exception as e:
        logger.error(f"Video Indexer Failed: {e}")
        
        return {
            "errors": [str(e)],
            "final_status": "FAIL",
            "transcript": "",
            "ocr_text": []
        }
        
# Node 2: Compliance Auditor
def audio_content_node(state:VideoAuditState) -> Dict[str, Any]:
    """
    Performs Retrieval Augmented Generation to audit the content - brand video
    
    """
    logger.info("-----[Node: Auditor] querying knowledge base and LLM")
    
    
        
        
    
    
    


