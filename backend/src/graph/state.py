import operator
from typing import Annotated, List, Dict, Optional, TypedDict, Any

## Define the schema for a single compliance result
## Error report
class Complianceissue(TypedDict):
    category: str
    description: str  ## specific detail of viaolation
    severity: str     ## critical | warning
    timestamp: Optional[str]
    
class VideoAuditState(TypedDict):
    """
    Defines the data schema for langgraph
    Main container: holds all the information about the audit
    right from initial URL to final report 
    """
    ## input parameters
    video_url:str
    video_id:str
    
    ## ingestion and extraction data
    local_file_path: Optional[str]
    video_metadata: Dict[str, Any]
    transcript: Optional[str]
    ocr_text: List[str]
    
    ## analysis output
    ## store the list of all the violations found by AI
    compliance_result: Annotated[List[Complianceissue], operator.add]
    
    ## final deliverable
    final_status: str  ## PASS | FAIL
    final_report: str  ## markdown
    
    ## system observability
    ## API timeout, system level errors
    
    errors: Annotated[List[str], operator.add]