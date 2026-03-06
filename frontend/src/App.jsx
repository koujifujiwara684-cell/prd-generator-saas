import React, { useState, useEffect } from 'react';
import { prdAPI } from './api/client';
import ProjectForm from './components/ProjectForm';
import ProgressView from './components/ProgressView';
import PRDEditor from './components/PRDEditor';
import ProjectList from './components/ProjectList';

function App() {
  const [projects, setProjects] = useState([]);
  const [selectedProject, setSelectedProject] = useState(null);
  const [generating, setGenerating] = useState(false);

  useEffect(() => {
    loadProjects();
  }, []);

  const loadProjects = async () => {
    try {
      const data = await prdAPI.listProjects(20, 0);
      setProjects(data);
    } catch (error) {
      console.error('Failed to load projects:', error);
    }
  };

  const handleProjectCreated = async (project) => {
    setSelectedProject(project);
    loadProjects();
    // Auto-start generation
    await handleGeneratePRD(project.id);
  };

  const handleGeneratePRD = async (projectId) => {
    setGenerating(true);
    try {
      const updatedProject = await prdAPI.generatePRD(projectId);
      setSelectedProject(updatedProject);
      loadProjects();
    } catch (error) {
      console.error('Generation failed:', error);
      alert('PRD generation failed: ' + (error.response?.data?.detail || error.message));
    } finally {
      setGenerating(false);
    }
  };

  const handleSelectProject = (project) => {
    setSelectedProject(project);
    if (project.status === 'draft') {
      handleGeneratePRD(project.id);
    }
  };

  const handleDeleteProject = async (projectId) => {
    if (confirm('Are you sure you want to delete this project?')) {
      try {
        await prdAPI.deleteProject(projectId);
        loadProjects();
        if (selectedProject?.id === projectId) {
          setSelectedProject(null);
        }
      } catch (error) {
        console.error('Delete failed:', error);
      }
    }
  };

  const handleSavePRD = async (content) => {
    if (!selectedProject) return;
    try {
      // In production, implement update endpoint
      alert('PRD saved locally. Backend update endpoint needed for persistence.');
    } catch (error) {
      console.error('Save failed:', error);
    }
  };

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
          <h1 className="text-3xl font-bold text-gray-900">
            🦞 PRD Generator SaaS
          </h1>
          <p className="mt-2 text-gray-600">
            AI-driven PRD creation with multi-agent collaboration
          </p>
        </div>
      </header>

      <main className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Column - Forms and Lists */}
          <div className="lg:col-span-1">
            <ProjectForm onProjectCreated={handleProjectCreated} />
            <ProjectList
              projects={projects}
              onSelectProject={handleSelectProject}
              onDeleteProject={handleDeleteProject}
            />
          </div>

          {/* Right Column - Editor and Progress */}
          <div className="lg:col-span-2">
            {selectedProject ? (
              <>
                <div className="mb-6">
                  <h2 className="text-2xl font-bold text-gray-800 mb-2">
                    {selectedProject.title}
                  </h2>
                  <ProgressView
                    status={selectedProject.status}
                    progress={selectedProject.progress}
                    currentStep={selectedProject.metadata?.current_step || 'Ready'}
                  />
                </div>

                {selectedProject.prd_content ? (
                  <PRDEditor
                    content={selectedProject.prd_content}
                    onSave={handleSavePRD}
                  />
                ) : (
                  <div className="bg-white rounded-lg shadow-md p-6 text-center">
                    {generating ? (
                      <div>
                        <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mb-4"></div>
                        <p className="text-gray-600">Generating PRD with AI agents...</p>
                      </div>
                    ) : (
                      <p className="text-gray-600">
                        Click "Generate PRD" to start the multi-agent workflow
                      </p>
                    )}
                  </div>
                )}
              </>
            ) : (
              <div className="bg-white rounded-lg shadow-md p-6 text-center">
                <p className="text-gray-600">
                  Select a project from the list or create a new one to get started
                </p>
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
