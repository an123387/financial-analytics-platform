# -*- coding: utf-8 -*-
"""
Trading signal generation based on technical analysis
"""

import logging
from typing import Dict, List
from enum import Enum
import numpy as np

logger = logging.getLogger(__name__)

class SignalType(Enum):
    BUY = 'buy'
    SELL = 'sell'
    STRONG_BUY = 'strong_buy'
    STRONG_SELL = 'strong_sell'
    HOLD = 'hold'

class SignalGenerator:
    """
    Generate trading signals based on technical indicators
    """
    
    @staticmethod
    def generate_signals(indicators: Dict) -> Dict:
        """
        Generate comprehensive trading signals
        
        Args:
            indicators: Dictionary with all technical indicators
        
        Returns:
            Dictionary with signals and confidence scores
        """
        signals = {
            'ma_signal': SignalGenerator._analyze_ma(indicators),
            'macd_signal': SignalGenerator._analyze_macd(indicators),
            'rsi_signal': SignalGenerator._analyze_rsi(indicators),
            'stoch_signal': SignalGenerator._analyze_stochastic(indicators),
            'bb_signal': SignalGenerator._analyze_bollinger(indicators),
            'trend_signal': SignalGenerator._analyze_trend(indicators),
        }
        
        # Calculate overall signal
        signals['overall'] = SignalGenerator._synthesize_signals(signals)
        
        return signals
    
    @staticmethod
    def _analyze_ma(indicators: Dict) -> Dict:
        """
        Moving Average signals
        """
        ma5 = indicators.get('ma5')
        ma10 = indicators.get('ma10')
        ma20 = indicators.get('ma20')
        
        signal = SignalType.HOLD
        confidence = 0.0
        
        if all(v is not None for v in [ma5, ma10, ma20]):
            if ma5 > ma10 > ma20:
                signal = SignalType.BUY
                confidence = 0.8
            elif ma5 < ma10 < ma20:
                signal = SignalType.SELL
                confidence = 0.8
        
        return {
            'signal': signal.value,
            'confidence': confidence,
            'reason': f'MA5: {ma5}, MA10: {ma10}, MA20: {ma20}'
        }
    
    @staticmethod
    def _analyze_macd(indicators: Dict) -> Dict:
        """
        MACD signals
        """
        macd_dif = indicators.get('macd_dif')
        macd_dea = indicators.get('macd_dea')
        macd_hist = indicators.get('macd_hist')
        
        signal = SignalType.HOLD
        confidence = 0.0
        
        if all(v is not None for v in [macd_dif, macd_dea, macd_hist]):
            if macd_hist > 0 and macd_dif > macd_dea:
                signal = SignalType.BUY
                confidence = 0.7
            elif macd_hist < 0 and macd_dif < macd_dea:
                signal = SignalType.SELL
                confidence = 0.7
        
        return {
            'signal': signal.value,
            'confidence': confidence,
            'reason': f'DIF: {macd_dif}, DEA: {macd_dea}, HIST: {macd_hist}'
        }
    
    @staticmethod
    def _analyze_rsi(indicators: Dict) -> Dict:
        """
        RSI signals
        
        RSI < 30: Oversold (potential buy)
        RSI > 70: Overbought (potential sell)
        """
        rsi = indicators.get('rsi')
        
        signal = SignalType.HOLD
        confidence = 0.0
        
        if rsi is not None:
            if rsi < 30:
                signal = SignalType.BUY
                confidence = 0.6 + (30 - rsi) / 30 * 0.2
            elif rsi > 70:
                signal = SignalType.SELL
                confidence = 0.6 + (rsi - 70) / 30 * 0.2
        
        return {
            'signal': signal.value,
            'confidence': min(confidence, 1.0),
            'reason': f'RSI: {rsi}'
        }
    
    @staticmethod
    def _analyze_stochastic(indicators: Dict) -> Dict:
        """
        Stochastic (KDJ) signals
        """
        k = indicators.get('k')
        d = indicators.get('d')
        j = indicators.get('j')
        
        signal = SignalType.HOLD
        confidence = 0.0
        
        if all(v is not None for v in [k, d, j]):
            if k < 20 and d < 20:
                signal = SignalType.BUY
                confidence = 0.7
            elif k > 80 and d > 80:
                signal = SignalType.SELL
                confidence = 0.7
        
        return {
            'signal': signal.value,
            'confidence': confidence,
            'reason': f'K: {k}, D: {d}, J: {j}'
        }
    
    @staticmethod
    def _analyze_bollinger(indicators: Dict) -> Dict:
        """
        Bollinger Bands signals
        """
        bb_upper = indicators.get('bb_upper')
        bb_middle = indicators.get('bb_middle')
        bb_lower = indicators.get('bb_lower')
        sr = indicators.get('support_resistance', {})
        current = sr.get('current')
        
        signal = SignalType.HOLD
        confidence = 0.0
        
        if all(v is not None for v in [bb_upper, bb_middle, bb_lower, current]):
            if current < bb_lower:
                signal = SignalType.BUY
                confidence = 0.65
            elif current > bb_upper:
                signal = SignalType.SELL
                confidence = 0.65
        
        return {
            'signal': signal.value,
            'confidence': confidence,
            'reason': f'Price: {current}, Upper: {bb_upper}, Lower: {bb_lower}'
        }
    
    @staticmethod
    def _analyze_trend(indicators: Dict) -> Dict:
        """
        Trend analysis based on multiple indicators
        """
        adx = indicators.get('adx')
        sr = indicators.get('support_resistance', {})
        current = sr.get('current')
        support = sr.get('support')
        resistance = sr.get('resistance')
        
        signal = SignalType.HOLD
        confidence = 0.0
        
        if adx is not None:
            if adx > 40:
                if current > support:
                    signal = SignalType.BUY
                else:
                    signal = SignalType.SELL
                confidence = 0.8
            elif adx < 20:
                signal = SignalType.HOLD
                confidence = 0.3
        
        return {
            'signal': signal.value,
            'confidence': confidence,
            'reason': f'ADX: {adx}, Trend Strength: {"Strong" if adx and adx > 40 else "Weak"}'
        }
    
    @staticmethod
    def _synthesize_signals(signals: Dict) -> Dict:
        """
        Synthesize all signals into a single recommendation
        """
        signal_scores = {}
        total_confidence = 0.0
        
        for signal_name, signal_data in signals.items():
            if signal_name == 'overall':
                continue
            
            signal_type = signal_data.get('signal')
            confidence = signal_data.get('confidence', 0.0)
            
            # Score mapping
            if signal_type == 'strong_buy':
                score = 2.0
            elif signal_type == 'buy':
                score = 1.0
            elif signal_type == 'strong_sell':
                score = -2.0
            elif signal_type == 'sell':
                score = -1.0
            else:  # hold
                score = 0.0
            
            weighted_score = score * confidence
            signal_scores[signal_name] = weighted_score
            total_confidence += confidence
        
        # Calculate average score
        avg_score = sum(signal_scores.values()) / len(signal_scores) if signal_scores else 0.0
        
        # Determine final signal
        if avg_score > 0.5:
            final_signal = SignalType.BUY
        elif avg_score < -0.5:
            final_signal = SignalType.SELL
        else:
            final_signal = SignalType.HOLD
        
        confidence = min(abs(avg_score) / 2.0, 1.0) if avg_score != 0 else 0.0
        
        return {
            'signal': final_signal.value,
            'confidence': confidence,
            'average_score': avg_score,
            'component_signals': signal_scores
        }
