import React from 'react';

const FuncionarioCard = ({ funcionario }) => {
  return (
    <div className="w-full max-w-sm bg-white border border-gray-200 rounded-lg shadow-md">
      <div className="flex flex-col items-center pb-10">
        <img className="w-24 h-24 mb-3 rounded-full shadow-lg" src={funcionario.imageUrl || 'https://via.placeholder.com/150'} alt={funcionario.nome_usuario} />
        <h5 className="mb-1 text-xl font-medium text-gray-900">{funcionario.nome_usuario}</h5>
        <span className="text-sm text-gray-500">{funcionario.role}</span>
        <div className="flex mt-4 md:mt-6">
          <a href="#" className="inline-flex items-center px-4 py-2 text-sm font-medium text-center text-white bg-blue-700 rounded-lg hover:bg-blue-800 focus:ring-4 focus:outline-none focus:ring-blue-300">Adicionar foto</a>
          <a href="#" className="py-2 px-4 ms-2 text-sm font-medium text-gray-900 focus:outline-none bg-white rounded-lg border border-gray-200 hover:bg-gray-100 hover:text-blue-700 focus:z-10 focus:ring-4 focus:ring-gray-100">Mensagem</a>
        </div>
      </div>
    </div>
  );
};

export default FuncionarioCard;


