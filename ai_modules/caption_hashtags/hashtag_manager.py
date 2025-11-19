import json
import logging
from pathlib import Path
from typing import List, Dict

class HashtagManager:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.hashtags_path = Path(__file__).parent / 'hashtag_research'
        self.campaign_path = Path(__file__).parent / 'campaign_hashtags'
        
        self.hashtag_db = self._load_hashtag_database()
    
    def generate_hashtags(self, content_idea: Dict, count: int = 20) -> List[str]:
        """Generate optimized hashtags for content"""
        try:
            # Get base hashtags based on topic
            base_hashtags = self._get_topic_hashtags(content_idea['theme'])
            
            # Get trending hashtags
            trending_hashtags = self._get_trending_hashtags()
            
            # Get campaign-specific hashtags
            campaign_hashtags = self._get_campaign_hashtags()
            
            # Combine and optimize
            all_hashtags = base_hashtags + trending_hashtags + campaign_hashtags
            optimized_hashtags = self._optimize_hashtags(all_hashtags, content_idea)
            
            return optimized_hashtags[:count]
            
        except Exception as e:
            self.logger.error(f"Failed to generate hashtags: {e}")
            return []
    
    def _get_topic_hashtags(self, theme: str) -> List[str]:
        """Get hashtags based on content theme"""
        theme_hashtags = self.hashtag_db.get(theme.lower(), [])
        return theme_hashtags
    
    def _get_trending_hashtags(self) -> List[str]:
        """Get currently trending hashtags"""
        # This would integrate with trending APIs
        return ["#viral", "#trending", "#fyp"]
    
    def _get_campaign_hashtags(self) -> List[str]:
        """Get campaign-specific hashtags"""
        # Load from campaign files
        return ["#brandname", "#campaign2024"]
    
    def _optimize_hashtags(self, hashtags: List[str], content: Dict) -> List[str]:
        """Optimize hashtag selection based on content"""
        # Remove duplicates and sort by relevance
        unique_hashtags = list(set(hashtags))
        return sorted(unique_hashtags, key=lambda x: len(x))[:30]
    
    def _load_hashtag_database(self) -> Dict:
        """Load hashtag database from files"""
        database = {}
        
        try:
            hashtag_files = self.hashtags_path.glob("*.json")
            
            for file_path in hashtag_files:
                with open(file_path, 'r') as f:
                    category = file_path.stem
                    database[category] = json.load(f)
                    
        except Exception as e:
            self.logger.error(f"Failed to load hashtag database: {e}")
        
        return database
