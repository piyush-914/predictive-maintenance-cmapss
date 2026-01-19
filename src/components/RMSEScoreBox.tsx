import { motion } from 'motion/react';

interface RMSEScoreBoxProps {
  score: number;
}

export function RMSEScoreBox({ score }: RMSEScoreBoxProps) {
  // RMSE typically should be low - higher values indicate more error
  const getErrorLevel = (score: number) => {
    if (score < 0.05) return { color: 'rgb(34, 197, 94)', label: 'Excellent', percentage: (score / 0.1) * 100 };
    if (score < 0.08) return { color: 'rgb(234, 179, 8)', label: 'Acceptable', percentage: (score / 0.1) * 100 };
    return { color: 'rgb(239, 68, 68)', label: 'High Error', percentage: Math.min((score / 0.1) * 100, 100) };
  };

  const errorLevel = getErrorLevel(score);

  return (
    <motion.div
      className="bg-gradient-to-br from-purple-950/40 to-black/60 backdrop-blur-sm border border-purple-500/30 rounded-lg p-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, delay: 0.1 }}
      whileHover={{ scale: 1.02, borderColor: 'rgba(168, 85, 247, 0.5)' }}
    >
      <h3 className="text-purple-400 text-sm mb-2 uppercase tracking-wider">
        RMSE Score
      </h3>
      <div className="flex items-baseline gap-2 mb-3">
        <motion.span
          className="text-4xl font-bold text-purple-200"
          key={score}
          initial={{ scale: 1.2, color: 'rgb(233, 213, 255)' }}
          animate={{ scale: 1, color: 'rgb(233, 213, 255)' }}
          transition={{ duration: 0.3 }}
        >
          {score.toFixed(4)}
        </motion.span>
        <span className="text-sm text-purple-300/70">{errorLevel.label}</span>
      </div>
      
      {/* Error level bar */}
      <div className="mb-2">
        <div className="w-full bg-black/40 rounded-full h-2 overflow-hidden">
          <motion.div
            className="h-full rounded-full"
            style={{ backgroundColor: errorLevel.color }}
            initial={{ width: 0 }}
            animate={{ width: `${errorLevel.percentage}%` }}
            transition={{ duration: 0.8, ease: "easeOut" }}
          />
        </div>
      </div>
      
      <p className="text-purple-300/50 text-sm">Root Mean Square Error</p>
    </motion.div>
  );
}
