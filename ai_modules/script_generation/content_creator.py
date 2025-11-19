import openai
import logging
from typing import List, Dict
from pathlib import Path

class ContentCreator:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.templates_path = Path(__file__).parent / 'story_structures'
        
    def generate_content_ideas(self, count: int = 5) -> List[Dict]:
        """Generate content ideas using GPT-4"""
        try:
            prompt = """
            Generate {count} engaging content ideas for social media growth.
            Each idea should include:
            - A catchy title
            - Main topic/theme
            - Target audience
            - Potential viral factors
            - Platform suitability (Instagram/TikTok/YouTube)
            
            Format as JSON list.
            """.format(count=count)
            
            response = openai.ChatCompletion.create(
                model="gpt-4-1106-preview",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.8,
                max_tokens=1000
            )
            
            ideas = json.loads(response.choices[0].message.content)
            return ideas[:count]
            
        except Exception as e:
            self.logger.error(f"Failed to generate content ideas: {e}")
            return []
    
    def create_video_script(self, idea: Dict) -> Dict:
        """Create a detailed video script from an idea"""
        try:
            template = self._select_template(idea['theme'])
            
            prompt = f"""
            Create a video script based on this idea: {idea['title']}
            Theme: {idea['theme']}
            Target audience: {idea['target_audience']}
            
            Use this structure:
            {template}
            
            Make it engaging and platform-optimized.
            """
            
            response = openai.ChatCompletion.create(
                model="gpt-4-1106-preview",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1500
            )
            
            script = response.choices[0].message.content
            return {
                'idea': idea,
                'script': script,
                'length': self._estimate_duration(script)
            }
            
        except Exception as e:
            self.logger.error(f"Failed to create video script: {e}")
            return None
    
    def generate_caption(self, script: Dict) -> str:
        """Generate engaging social media caption"""
        try:
            prompt = f"""
            Create an engaging social media caption for this video:
            Title: {script['idea']['title']}
            Script: {script['script'][:500]}...
            
            Make it:
            - Attention-grabbing
            - Platform-optimized
            - Include call-to-action
            - Emoji-friendly but not excessive
            """
            
            response = openai.ChatCompletion.create(
                model="gpt-4-1106-preview",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.8,
                max_tokens=300
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            self.logger.error(f"Failed to generate caption: {e}")
            return ""
    
    def _select_template(self, theme: str) -> str:
        """Select appropriate script template"""
        # Implementation for template selection
        return "Standard video structure"
    
    def _estimate_duration(self, script: str) -> int:
        """Estimate video duration in seconds"""
        words = len(script.split())
        return words // 3  # Approximate seconds at 3 words per second
