import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api/',
});

export const getFaculties = () => api.get('faculties/');
export const getLevels = (facultyId) => api.get(`levels/?faculty_id=${facultyId}`);
export const getChapters = (levelId) => api.get(`chapters/?level_id=${levelId}`);
export const getQuestions = (chapterId) => api.get(`questions/?chapter_id=${chapterId}`);
export const getCombinedQuestions = (levelId) => api.get(`questions/combined/?level_id=${levelId}`);
export const submitAttempt = (levelId, answers, questionIds) => api.post('submit-attempt/', { level_id: levelId, answers, question_ids: questionIds });

// Admin CRUD calls
export const createFaculty = (data) => api.post('faculties/', data);
export const deleteFaculty = (id) => api.delete(`faculties/${id}/`);

export const createLevel = (data) => api.post('levels/', data);
export const deleteLevel = (id) => api.delete(`levels/${id}/`);

export const createChapter = (data) => api.post('chapters/', data);
export const deleteChapter = (id) => api.delete(`chapters/${id}/`);

export const createQuestion = (data) => api.post('questions/', data);
export const deleteQuestion = (id) => api.delete(`questions/${id}/`);

export default api;
