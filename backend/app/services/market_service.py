"""AI-powered Signal Assistant for market analysis and education"""
from typing import Optional
import openai
from app.core.config import settings

class SignalAI:
    """Signal AI Assistant for market analysis and education"""
    
    def __init__(self):
        self.api_key = settings.OPENAI_API_KEY
        self.model = settings.OPENAI_MODEL
        openai.api_key = self.api_key
    
    async def explain_indicator(self, indicator_name: str) -> str:
        """
        Explain a technical indicator in detail.
        
        Returns: Explanation, formula, how to use it, bullish/bearish signals
        """
        prompt = f"""
        Provide a comprehensive educational explanation of the {indicator_name} technical indicator.
        Include:
        1. What it is and how it works
        2. Formula/Calculation
        3. How to interpret it
        4. Bullish signals
        5. Bearish signals
        6. Best use cases
        7. Limitations
        
        Keep the explanation beginner-friendly but detailed.
        """
        
        return await self._call_openai(prompt)
    
    async def analyze_chart_pattern(self, pattern_name: str, context: str) -> str:
        """
        Analyze and explain a chart pattern.
        
        Returns: Pattern analysis, implications, limitations
        """
        prompt = f"""
        Analyze the {pattern_name} chart pattern.
        Context: {context}
        
        Provide:
        1. What the pattern is
        2. How to identify it
        3. What it may indicate
        4. Typical price targets
        5. Limitations and false signals
        6. Best trading approach
        
        Remember: This is educational information, not financial advice.
        """
        
        return await self._call_openai(prompt)
    
    async def analyze_candlestick(self, candlestick_type: str) -> str:
        """
        Explain a candlestick pattern.
        
        Returns: Pattern explanation, meaning, context
        """
        prompt = f"""
        Explain the {candlestick_type} candlestick pattern.
        
        Include:
        1. Visual appearance
        2. What it represents
        3. Bullish or bearish context
        4. Reliability
        5. How to trade it
        6. When it appears
        
        Educational explanation only.
        """
        
        return await self._call_openai(prompt)
    
    async def explain_valuation_metrics(self) -> str:
        """
        Explain company valuation metrics.
        """
        prompt = """
        Provide a comprehensive guide to company valuation metrics including:
        1. P/E Ratio
        2. PEG Ratio
        3. EV/EBITDA
        4. Price-to-Book
        5. Free Cash Flow
        6. Dividend Yield
        7. ROE and ROA
        
        For each metric:
        - What it measures
        - How to calculate it
        - What's considered good/bad
        - Limitations
        
        Keep it educational.
        """
        
        return await self._call_openai(prompt)
    
    async def compare_stocks(self, stock1: str, stock2: str) -> str:
        """
        Compare two stocks.
        
        Returns: Side-by-side comparison
        """
        prompt = f"""
        Provide an educational comparison between {stock1} and {stock2}.
        
        Compare:
        1. Industry and sector
        2. Recent performance
        3. Valuation metrics
        4. Financial health
        5. Growth prospects
        6. Risk factors
        
        Note: This is educational analysis, not investment recommendation.
        """
        
        return await self._call_openai(prompt)
    
    async def market_summary(self) -> str:
        """
        Generate AI market summary.
        """
        prompt = """
        Provide a current market summary covering:
        1. Major indices performance
        2. Market sentiment
        3. Key economic events
        4. Sector performance
        5. Notable market movers
        6. Economic outlook
        
        Keep it concise and informative.
        """
        
        return await self._call_openai(prompt)
    
    async def answer_finance_question(self, question: str) -> str:
        """
        Answer a general finance/investing question.
        """
        prompt = f"""
        Answer this investing/finance question:
        {question}
        
        Important: Start your answer with a disclaimer that this is educational
        information and not personalized financial advice. Users should consult
        a qualified financial advisor for specific investment decisions.
        
        Provide a clear, educational answer.
        """
        
        return await self._call_openai(prompt)
    
    async def _call_openai(self, prompt: str) -> str:
        """
        Call OpenAI API with the prompt.
        """
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are Signal Cheak, an educational AI assistant for investing and trading. You provide clear, educational explanations of financial concepts, technical analysis, and market dynamics. You always include disclaimers that your information is educational and not personalized financial advice."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=2000,
                temperature=0.7
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            print(f"Error calling OpenAI: {e}")
            return "Unable to generate response at this time."

# Technical Indicators Documentation
TECHNICAL_INDICATORS = {
    "RSI": "Relative Strength Index - Measures momentum and overbought/oversold conditions",
    "MACD": "Moving Average Convergence Divergence - Trend following momentum indicator",
    "SMA": "Simple Moving Average - Average price over a specified period",
    "EMA": "Exponential Moving Average - Weighted moving average giving more weight to recent prices",
    "VWAP": "Volume Weighted Average Price - Average price weighted by volume",
    "ATR": "Average True Range - Measures volatility",
    "ADX": "Average Directional Index - Measures trend strength",
    "BOLLINGER_BANDS": "Volatility bands placed above and below a moving average",
    "ICHIMOKU": "Ichimoku Cloud - Comprehensive indicator for support/resistance and trend",
    "FIBONACCI": "Fibonacci Retracement - Identifies potential support/resistance levels",
    "PIVOT_POINTS": "Technical support/resistance levels",
    "VOLUME_PROFILE": "Shows volume traded at each price level",
    "OBV": "On-Balance Volume - Momentum indicator using volume",
    "STOCHASTIC": "Stochastic Oscillator - Compares closing price to price range"
}

CHART_PATTERNS = {
    "DOUBLE_TOP": "Bearish reversal pattern - resistance rejected twice",
    "DOUBLE_BOTTOM": "Bullish reversal pattern - support tested twice",
    "HEAD_SHOULDERS": "Bearish reversal pattern - three peaks with middle highest",
    "INVERSE_HEAD_SHOULDERS": "Bullish reversal pattern - three troughs with middle lowest",
    "TRIANGLE": "Continuation pattern - converging trend lines",
    "ASCENDING_TRIANGLE": "Bullish continuation pattern",
    "DESCENDING_TRIANGLE": "Bearish continuation pattern",
    "FLAG": "Continuation pattern - rectangular shape",
    "PENNANT": "Continuation pattern - small triangle",
    "RECTANGLE": "Consolidation pattern - horizontal support/resistance",
    "WEDGE": "Reversal pattern - converging lines with slope",
    "CUP_HANDLE": "Bullish continuation pattern - cup shape with handle"
}

CANDLESTICK_PATTERNS = {
    "DOJI": "Indecision - open and close are the same",
    "HAMMER": "Bullish reversal - small body with long lower wick",
    "HANGING_MAN": "Bearish reversal - similar to hammer but bearish context",
    "SHOOTING_STAR": "Bearish reversal - small body with long upper wick",
    "ENGULFING": "Reversal pattern - larger candle engulfs previous candle",
    "HARAMI": "Reversal pattern - small candle inside previous candle",
    "MORNING_STAR": "Bullish reversal - three candle pattern",
    "EVENING_STAR": "Bearish reversal - three candle pattern",
    "THREE_WHITE_SOLDIERS": "Bullish continuation - three increasing closes",
    "THREE_BLACK_CROWS": "Bearish continuation - three decreasing closes"
}
