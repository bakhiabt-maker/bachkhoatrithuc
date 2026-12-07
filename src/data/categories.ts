export interface Category {
  slug: string;
  name: string;
  icon: string;
  color: string;
  description: string;
}

export const CATEGORIES: Category[] = [
  { slug: 'vu-tru', name: 'Vũ trụ', icon: '🪐', color: '#3B4FD8', description: 'Thiên văn, hành tinh, thám hiểm không gian.' },
  { slug: 'khoa-hoc', name: 'Khoa học', icon: '🔬', color: '#0A7EA4', description: 'Vật lý, hóa học và những phát hiện mới.' },
  { slug: 'cong-nghe', name: 'Công nghệ', icon: '💡', color: '#7A3FD0', description: 'AI, phát minh, thiết bị và tương lai số.' },
  { slug: 'sinh-hoc', name: 'Thế giới sinh vật', icon: '🦎', color: '#2F8A3B', description: 'Động vật, thực vật và sự sống kỳ thú.' },
  { slug: 'suc-khoe', name: 'Sức khỏe', icon: '🫀', color: '#D0344F', description: 'Cơ thể người, y học và lối sống khỏe.' },
  { slug: 'lich-su', name: 'Lịch sử', icon: '🏺', color: '#B8650B', description: 'Nền văn minh, khảo cổ và bí ẩn quá khứ.' },
  { slug: 'trai-dat', name: 'Trái Đất', icon: '🌋', color: '#E0552E', description: 'Địa chất, khí hậu, môi trường và thiên tai.' },
  { slug: 'kham-pha', name: 'Khám phá', icon: '🧭', color: '#11867A', description: 'Chuyện lạ, hỏi đáp và kiến thức thú vị.' },
];

export const CATEGORY_SLUGS = CATEGORIES.map((c) => c.slug);

export function getCategory(slug: string): Category {
  return CATEGORIES.find((c) => c.slug === slug) ?? CATEGORIES[0];
}
