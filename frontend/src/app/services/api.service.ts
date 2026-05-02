// import { Injectable } from '@angular/core';
// import { HttpClient, HttpHeaders } from '@angular/common/http';
// import { Observable } from 'rxjs';

// @Injectable({ providedIn: 'root' })
// export class ApiService {
//   private baseUrl = 'http://127.0.0.1:5000';
//   currentUser: any = JSON.parse(localStorage.getItem('user') || 'null');

//   constructor(private http: HttpClient) {}

//   // ✅ פונקציה עזר לקבלת Headers עם Token
//   private getHeaders(): HttpHeaders {
//     const token = localStorage.getItem('access_token');
//     return new HttpHeaders({
//       'Content-Type': 'application/json',
//       'Authorization': token ? `Bearer ${token}` : ''
//     });
//   }

//   // התחברות והרשמה
//   register(user: any): Observable<any> { 
//     return this.http.post(`${this.baseUrl}/register`, user); 
//   }
  
//   login(creds: any): Observable<any> { 
//     return this.http.post(`${this.baseUrl}/login`, creds); 
//   }

//   logout(): Observable<any> { 
//     return this.http.post(`${this.baseUrl}/logout`, {}, { 
//       headers: this.getHeaders() 
//     }); 
//   }
  
//   // מתכונים וחיפוש - ללא הרשאה
//   // getAllRecipes(): Observable<any[]> { 
//   //   return this.http.get<any[]>(`${this.baseUrl}/all_recipes`); 
//   // }
  
//   getRecipe(id: number): Observable<any> { 
//     return this.http.get(`${this.baseUrl}/recipes/${id}`); 
//   }
  
//   search(ings: string[]): Observable<any> { 
//     return this.http.post(`${this.baseUrl}/search_by_ingredients`, { ingredients: ings }); 
//   }
  
//   // ✅ ניהול מתכונים - דורש Token
//   addRecipe(recipe: any): Observable<any> { 
//     return this.http.post(`${this.baseUrl}/recipes`, recipe, { 
//       headers: this.getHeaders() 
//     }); 
//   }
  
//   uploadImage(id: number, file: File): Observable<any> {
//     const fd = new FormData(); 
//     fd.append('image', file);
    
//     // ✅ FormData צריך Headers אחרים
//     const token = localStorage.getItem('access_token');
//     const headers = new HttpHeaders({
//       'Authorization': token ? `Bearer ${token}` : ''
//     });
    
//     return this.http.post(`${this.baseUrl}/recipes/${id}/upload_image`, fd, { 
//       headers: headers 
//     });
//   }

//   // ✅ ניהול אדמין - דורש Token
//   requestUploader(): Observable<any> { 
//     return this.http.post(`${this.baseUrl}/request_uploader`, {}, { 
//       headers: this.getHeaders() 
//     }); 
//   }
  
//   getPendingUsers(): Observable<any[]> { 
//     return this.http.get<any[]>(`${this.baseUrl}/admin/pending_users`, { 
//       headers: this.getHeaders() 
//     }); 
//   }
  
//   approveUser(id: number): Observable<any> { 
//     return this.http.post(`${this.baseUrl}/admin/approve_user/${id}`, {}, { 
//       headers: this.getHeaders() 
//     }); 
//   }
  
//   // deleteRecipe(id: number): Observable<any> { 
//   //   return this.http.delete(`${this.baseUrl}/recipes/${id}`, { 
//   //     headers: this.getHeaders() 
//   //   }); 
//   // }
// //   deleteRecipe(id: number): Observable<any> { 
// //   console.log("Sending delete for ID:", id);
// //   console.log("Token being sent:", localStorage.getItem('access_token'));
  
// //   return this.http.delete(`${this.baseUrl}/recipes/${id}`, { 
// //     headers: this.getHeaders() 
// //   }); 
// // }
// // // הוספה בתוך ה-ApiService
// // rateRecipe(recipeId: number, ratingData: { score: number, comment?: string }): Observable<any> {
// //   return this.http.post(`${this.baseUrl}/recipes/${recipeId}/rate`, ratingData, {
// //     headers: this.getHeaders()
// //   });
// // }
// // api.service.ts - עדכון פונקציות נבחרות
// getAllRecipes(params: any = {}): Observable<any> { 
//   // שליחת פרמטרים כגון page, sort_by, type ו-min_rating
//   return this.http.get<any>(`${this.baseUrl}/all_recipes`, { params }); 
// }

// deleteRecipe(id: number): Observable<any> { 
//   // שינוי הנתיב לנתיב המנהל החדש
//   return this.http.delete(`${this.baseUrl}/admin/recipes/${id}`, { 
//     headers: this.getHeaders() 
//   }); 
// }

// rateRecipe(recipeId: number, ratingData: { score: number, comment?: string }): Observable<any> {
//   // תמיכה בסכמת הדירוג החדשה (score ו-comment)
//   return this.http.post(`${this.baseUrl}/recipes/${recipeId}/rate`, ratingData, {
//     headers: this.getHeaders()
//   });
// }
// }
import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private baseUrl = 'http://127.0.0.1:5000';
  currentUser: any = JSON.parse(localStorage.getItem('user') || 'null');

  constructor(private http: HttpClient) {}

  // פונקציית עזר להוספת ה-Token לכל בקשה מאובטחת
  private getHeaders(): HttpHeaders {
    const token = localStorage.getItem('access_token');
    return new HttpHeaders({
      'Content-Type': 'application/json',
      'Authorization': token ? `Bearer ${token}` : ''
    });
  }

  // --- ניהול משתמשים ואימות ---
  register(user: any): Observable<any> { 
    return this.http.post(`${this.baseUrl}/register`, user); 
  }
  
  login(creds: any): Observable<any> { 
    return this.http.post(`${this.baseUrl}/login`, creds); 
  }

  logout(): Observable<any> { 
    return this.http.post(`${this.baseUrl}/logout`, {}, { headers: this.getHeaders() }); 
  }

  requestUploader(): Observable<any> { 
    return this.http.post(`${this.baseUrl}/request_uploader`, {}, { headers: this.getHeaders() }); 
  }

  // --- ניהול מתכונים (עבור גלריה וחיפוש) ---
  // הפונקציה כוללת כעת את כל הפרמטרים שהשרת מצפה לקבל
  getAllRecipes(page: number = 1, sortBy: string = 'newest', type?: string): Observable<any> {
    let params = new HttpParams()
      .set('page', page.toString())
      .set('sort_by', sortBy);
    
    if (type && type !== 'All') {
      params = params.set('type', type);
    }
    return this.http.get(`${this.baseUrl}/all_recipes`, { params });
  }
  
  getRecipe(id: number): Observable<any> { 
    return this.http.get(`${this.baseUrl}/recipes/${id}`); 
  }
  
  search(ings: string[]): Observable<any> { 
    return this.http.post(`${this.baseUrl}/search_by_ingredients`, { ingredients: ings }); 
  }

  // --- פעולות כתיבה ודירוג ---
  addRecipe(recipe: any): Observable<any> { 
    return this.http.post(`${this.baseUrl}/recipes`, recipe, { headers: this.getHeaders() }); 
  }

  rateRecipe(recipeId: number, ratingData: { score: number, comment?: string }): Observable<any> {
    return this.http.post(`${this.baseUrl}/recipes/${recipeId}/rate`, ratingData, { headers: this.getHeaders() });
  }
  
  uploadImage(id: number, file: File): Observable<any> {
    const fd = new FormData(); 
    fd.append('image', file);
    const token = localStorage.getItem('access_token');
    const headers = new HttpHeaders({ 'Authorization': token ? `Bearer ${token}` : '' });
    return this.http.post(`${this.baseUrl}/recipes/${id}/upload_image`, fd, { headers });
  }

  // --- פאנל ניהול (Admin) ---
  getPendingUsers(): Observable<any[]> { 
    return this.http.get<any[]>(`${this.baseUrl}/admin/pending_users`, { headers: this.getHeaders() }); 
  }
  
  approveUser(id: number): Observable<any> { 
    return this.http.post(`${this.baseUrl}/admin/approve_user/${id}`, {}, { headers: this.getHeaders() }); 
  }
  
  deleteRecipe(id: number): Observable<any> { 
    // שימוש בנתיב המנהל המיוחד למחיקה
    return this.http.delete(`${this.baseUrl}/admin/recipes/${id}`, { headers: this.getHeaders() }); 
  }
}
