import React from 'react';

function ProgressView({ status, progress, currentStep }) {
  const getStatusColor = () => {
    switch (status) {
      case 'generating': return 'bg-blue-600';
      case 'completed': return 'bg-green-600';
      case 'failed': return 'bg-red-600';
      default: return 'bg-gray-600';
    }
  };

  const getStepIcon = () => {
    switch (progress) {
      case 25: return '📋';
      case 50: return '👥';
      case 75: return '🔍';
      case 100: return '📄';
      default: return '⏳';
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6 mb-6">
      <h3 className="text-xl font-bold mb-4 text-gray-800">Generation Progress</h3>
      
      <div className="mb-4">
        <div className="flex justify-between items-center mb-2">
          <span className="text-sm font-medium text-gray-700">{currentStep || 'Waiting...'}</span>
          <span className="text-sm font-medium text-gray-700">{progress}%</span>
        </div>
        <div className="w-full bg-gray-200 rounded-full h-4">
          <div
            className={`${getStatusColor()} h-4 rounded-full transition-all duration-500`}
            style={{ width: `${progress}%` }}
          ></div>
        </div>
      </div>

      <div className="grid grid-cols-4 gap-2 text-center">
        <div className={`p-2 rounded ${progress >= 25 ? 'bg-blue-100' : 'bg-gray-100'}`}>
          <div className="text-2xl mb-1">📋</div>
          <div className="text-xs text-gray-600">需求分析</div>
        </div>
        <div className={`p-2 rounded ${progress >= 50 ? 'bg-blue-100' : 'bg-gray-100'}`}>
          <div className="text-2xl mb-1">👥</div>
          <div className="text-xs text-gray-600">用户研究</div>
        </div>
        <div className={`p-2 rounded ${progress >= 75 ? 'bg-blue-100' : 'bg-gray-100'}`}>
          <div className="text-2xl mb-1">🔍</div>
          <div className="text-xs text-gray-600">竞品分析</div>
        </div>
        <div className={`p-2 rounded ${progress >= 100 ? 'bg-blue-100' : 'bg-gray-100'}`}>
          <div className="text-2xl mb-1">📄</div>
          <div className="text-xs text-gray-600">PRD 撰写</div>
        </div>
      </div>

      {status === 'generating' && (
        <div className="mt-4 text-center">
          <div className="inline-block animate-spin rounded-full h-6 w-6 border-b-2 border-blue-600"></div>
          <p className="text-sm text-gray-600 mt-2">AI agents are working on your PRD...</p>
        </div>
      )}
    </div>
  );
}

export default ProgressView;
