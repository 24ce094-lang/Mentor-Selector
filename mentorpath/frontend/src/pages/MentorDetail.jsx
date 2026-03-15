import React, { useEffect, useState } from 'react';
import { fetchMentor } from '../services/mentors';
import { useParams } from 'react-router-dom';

export default function MentorDetail(){
  const { id } = useParams();
  const [mentor, setMentor] = useState(null);

  useEffect(()=>{
    if (!id) return;
    fetchMentor(id).then(setMentor).catch(console.error);
  }, [id]);

  if (!mentor) return <div>Loading...</div>;

  return (
    <div>
      <h2>{mentor.name}</h2>
      <p>{mentor.institution}</p>
      <img src={mentor.image} alt="" style={{width:200}}/>
      <div>{mentor.bio}</div>
    </div>
  );
}
